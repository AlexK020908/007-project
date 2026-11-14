# Experiment log and what to explore next

What we tried after the main study, what each showed, and the ideas still worth testing, ranked. Every
number below is on held-out time, and each comes with the command that produces it. Main results:
`results/evaluation.md` and `results/uncertainty.md`.

## Where the main study stands (2026-11-02)

| Wallets | XGBoost picks the bought coin | Agent precision / recall | Single prompt P / R |
|---|---|---|---|
| Bot (1) | 99% | 93% / 90% | 70% / 72% |
| Copytraders (2) | 100% | 91% / 94% | 77% / 86% |
| Humans (9) | 78% | 55% / 68% | 56% / 50% |

Chance precision is about 9% (1 bought coin among ~11 per moment). The agent's recall beats the single
prompt on 12 of 12 wallets (+16 points, p < 0.001); precision does not differ (p = 0.39). One line added
to each playbook, one pick per moment (analysis 6), raises precision to 69% for humans (recall 57%), 98%
for copytraders and 99% for the bot.

## Follow-up analyses (done)

### 1. Readable rules against XGBoost on the same question: readability costs ~16 points for humans
`python -m study.rules_vs_model` → `results/rules_vs_model.md`

XGBoost's usual score (pick the bought coin among ~11) answers an easier question than a playbook. Made
to say yes/no per coin and set to the playbook's recall:

| | Agent P | XGBoost P at the agent's recall | XGBoost recall at the agent's precision |
|---|---|---|---|
| Bot | 93% | 100% | 99% |
| Copytraders | 91% | 98% | 99% |
| Humans | 55% | 71% | 86% |

Bots' rules are near the model; humans' rules give up about 16 points of precision.

### 2. Is 55% the ceiling for a short playbook? Yes
`python -m study.distill_test` → `results/distill_test.md`

XGBoost squeezed into a small decision tree of playbook size, at the agent's recall (humans, mean):
XGBoost 71%; XGBoost as 8 rules 52%; as 16 rules 55%; 16 rules learned straight from the trades 55%;
**the agent's 4–6 rules 55%**. However a short playbook is made, it lands near 55%: the model's extra
accuracy is spread over many small interactions that do not fit in a few readable rules. One
exception: 3pwx (16-rule translation 77% vs the agent's 66%).

### 3. Do the playbooks buy recall by saying yes to everything? No
`results/rules_vs_model.md` (columns *says yes*, *yes per real buy*)

Humans: the playbooks say yes to 11.5% of coins when the wallets bought 9.1% (1.26 yes answers per real
buy; saying yes to everything would give 11). Bots and copytraders: about 1.0. The agent says yes a little
more often than the single prompt (11.5% vs 8.1% of coins for humans), which is part of its recall gain,
at the same precision. Clearest trade: 3vun (15.8% vs 5.2% of coins; recall 74% vs 33%, precision 44% vs 57%).

Pooled over all human coins: 10,181 yes answers, 5,184 right (51%), 2,396 of 7,580 buys missed. Per
wallet: tried 69%, 3pwx 65%, decu 63%, sneakky 60%, truno 59%, cented 53%, 5yrg 47%, 3vun 43%, pxgq 30%.

### 4. Market-relative features: no gain (125 Dune credits)
`python -m collect.market_rank fetch` then `build`, then `python -m study.feature_test --set market` →
`results/feature_test_market.md`

Hypothesis (from the agent's own caveats on tried: "it seems to pick the single hottest coin"; "many false
positives are the sibling copy it skipped"): people pick the hottest of several coins that fit their style,
which per-coin columns cannot see. Added, from the whole pump.fun market at each of 32,883 moments: the
coin's rank by buyers in the last 30 s and by buys in the last 5 s, how many coins were active, copies of
its name launched in the last 6 h, and whether a copy ranked above it.

- Bought coins were in the market's top 5 far more often than skipped ones (15% vs 2%), but XGBoost
  already had this through the coin's own buyer counts: picks 78.4% → 77.9%, precision at the agent's
  recall 70.8% → 70.6%.
- A hotter copy of the same name existed for 10% of bought coins and 9% of skipped ones: no signal.
- Shuffled-label test with the new columns: 7% (chance), so no leak.

Conclusion: the missing ~30% of human buying is not about how a coin compares with the market. We did not
rerun the agent with these columns.

### 5. Every other feature we could obtain: none adds a point (about 460 more Dune credits, no Anthropic spend)
`python -m study.feature_test --set <set>` → `results/feature_test_<set>.md`; what each set holds and how it
is built: Candidate features below

Is the ~30% of human buying that XGBoost misses information we had not collected? We listed what a trader
could have seen at the moment and we could still get with timestamps, on chain and off, built each as of
the moment, and gave it to XGBoost. Precision at the agent's recall, human wallets, without → with:

| Set | Without → with | Note |
|---|---|---|
| `website` (own site, domain age) | 70.9 → 71.8 | 9 wallets, 3 seeds; +1.4 to +3.8 on the three slow traders (5yrg, pxgq, 3vun), nothing on the fast ones |
| `price_path` (the last 1–5 min of trading) | 70.9 → 71.6 | 3 seeds; up on 7 of 9 wallets |
| `fresh` (recent buyers' wallets under a day old) | 70.8 → 71.1 | |
| `dev_sold` | 70.8 → 70.9 | |
| `koth` (pump.fun's front-page board) | 70.8 → 70.9 | |
| `snipers_left` | 70.9 → 70.8 | 3 seeds (one seed showed 71.2: luck) |
| `bundles` (launch buyers funded by one wallet) | 70.8 → 70.7 | |
| `market` (analysis 4) | 70.8 → 70.6 | |
| `smart` (top 500 profitable wallets) | 70.8 → 70.6 | |
| `themes` (name clusters, text flags) | 70.8 → 70.5 | |
| `kol` (185 FOMO-app traders) | 70.8 → 70.3 | |
| `image` | 71.5 → 71.2 | tried, sneakky, 5yrg, 3 seeds |
| `dex_paid` (paid DexScreener profile or ad) | 71.5 → 71.3 | tried, sneakky, 5yrg, 3 seeds; only 5yrg up (+1.6) |
| `tweet` (author reach, post kind, feeds) | 63.2 → 62.9 | Oct 3–21 only (the feed archive) |
| `engagement` | 63.2 → 63.0 | Oct 3–21 |
| `fomo_feed` (FOMO-app trades shown in J7) | 63.2 → 63.0 | Oct 3–21 |
| **The 10 whole-window sets together** | **70.9 → 70.8** | 3 seeds; picks 78.5% → 77.5% |
| **…plus the October feeds** | **63.2 → 63.3** | from Oct 3; picks 74.4% → 73.3% |

- No set leaks: the shuffled-label score stays at chance. One shuffling of the combined sets gave tried
  22% (41 held-out buys), but over 20 shufflings (`--shuffles 20`) tried was 5.6% → 6.5% and sneakky
  4.9% → 6.6%.
- Many columns separate bought from skipped coins on their own (bought coins traded far more in the last
  5 minutes, had more launch buyers, more often their own website), but XGBoost already sees the same thing
  in the coin's own counts; the new columns repeat it.
- Combining the sets does worse than the best set alone: price_path's +0.7 disappears among 52 new
  columns, most of them noise to the model.

### 6. One pick per moment: human precision 55% → 69%, free (no new runs)
`python -m study.playbook_variants` → `results/playbook_variants.md`

A wallet buys one coin at each moment, but the playbooks say yes to 1.26 coins per real buy (analysis 3),
and at most one per moment can be right. One line added to every playbook: *if several coins fit, take
the strongest rule's coin (the rule most precise in training), then the one with the most buying*, the
buying column chosen on training time. Precision / recall on held-out time:

| Wallets | As is | One pick | Busiest coin alone (no rules) | XGBoost, same question, same recall |
|---|---|---|---|---|
| Bot | 93% / 90% | 99% / 89% | 54% / 54% | 100% |
| Copytraders | 91% / 94% | 98% / 93% | 69% / 69% | 100% |
| Humans | 55% / 68% | 69% / 57% | 52% / 53% | 85% |

- Humans: precision up on all 9 wallets (+7 to +20 points), recall down 4 to 19 points. A trade, toward
  the precision a reader of the playbook wants. Bots and copytraders: nearly free.
- The rules carry the choice: the busiest coin alone gets 52%. Except tried, where it beats the playbook
  on both counts (78% / 78% vs 69% / 65%), as the agent itself suspected ("it seems to pick the single
  hottest coin").
- Readability still costs about 15 points: XGBoost answering the same question at the same recall gets 85%.
- Two other variants do not help: dropping rules that were weak in training (56% / 64%), and saying yes
  only where both runs agree (60% / 61%).

This changes the question from "would he buy this coin?" to "which coin did he pick, given that he bought
one then", the question XGBoost's picks score answers. It compares a coin with the moment's other coins,
which here are the study's sample of about ten comparable coins, not everything on the trader's screen.
Not run: letting the agent compare coins within a moment while it writes rules, so it chooses its own
tie-break (about $6 for one run per human wallet).

### 7. A wider comparison set for the slow traders: few buys back, and an easier comparison (1,684 Dune credits)
`experiments/config_slow_traders.toml`, then `python -m study.rescore wider --data <folder>` → `results/wider_set.md`

The four slow traders' study weeks collected again with skipped coins up to 3 days old (study: 1 day) and
quiet up to 15 minutes (study: 60 s); the bought coins are the same. Playbooks scored as submitted;
XGBoost refitted.

| Wallet | Set aside | New skipped coins older or quieter than any in the study | Agent P | R | Recovered buys the playbooks catch | XGBoost picks |
|---|---|---|---|---|---|---|
| 5yrg | 36% → 25% | 67% | 47% → 72% | 52% → 47% | 13% of 166 | 63% → 76% |
| pxgq | 37% → 32% | 48% | 30% → 42% | 36% → 34% | 13% of 319 | 54% → 61% |
| tried | 29% → 26% | 49% | 69% → 82% | 65% → 57% | 8% of 6 | 93% → 91% |
| sneakky | 29% → 23% | 72% | 60% → 80% | 81% → 79% | 50% of 21 | 84% → 95% |

- Few buys come back. What stays set aside is mostly not about the window: coins with no launch on record
  (8–12% of every wallet's buys), buys before any recorded trade (13% of pxgq's), coins older than 3 days
  (7–13% for 5yrg, sneakky, tried).
- Precision rises, but not because the playbooks explain more: about half to two thirds of the skipped
  coins are now older or quieter than anything the study compared with, and those are easy to reject.
- The recovered buys are a separate habit: the playbooks, written without them, catch 13% for 5yrg and pxgq.
- Not run: the agent on this set (~$5). Its precision would be on an easier comparison and not comparable
  with the study's. A fair set would draw skipped coins to match the bought coins' age and activity.

### Earlier, on decu only (before the main study; notes in the original working folder)
- Social features (tweet text, author activity) added nothing to the model; the tweet's age and whether
  the wallet had bought from the tweet's author before did help the rules.
- "Model picks, rules explain": XGBoost as the picker reached 78% precision at 82% recall on decu, better
  than any of its playbooks; the rules then serve as the explanation.
- Rules as trades: coins the rules flag returned +10% mean (−37% median) 5 minutes later; decu's own picks
  among them +30% mean. His edge was selection beyond the rules, and his exits.

### Data decisions along the way (each in the report or `docs/study_design.md`)
Set-aside rule for moments no skipped coin could resemble; held-out top-up for wallets whose buys bunch
into a few weeks; 13 agent runs redone after the vector index was down; two wallets excluded (a creator bot;
a wallet with 63 buys and 17% missing from Dune).

## What to explore next (ranked)

Rank weighs what each would show for the report and presentation against its cost. Budget left on
2026-11-02: about $8 of Anthropic credit, about 14,000 Dune credits until Nov 21.

| # | Idea | Why (evidence) | Cost | What it would show |
|---|---|---|---|---|
| 1 | **Agent without the `evaluate` tool** | The claim that the agent beats the single prompt *because it can test rules before submitting* is untested. `evaluate` is its second most used tool (252 calls in 48 runs) | ~$7 (12 runs) | Whether testing is what lifts recall; directly supports or refutes the main finding |
| 2 | **Would following a playbook make money?** | The `after_` columns (price 5 min and 1 h later) are already collected; never computed for the final playbooks | free | Practical impact: whether the rules pick coins that go up, against all skipped coins and against the wallet's own picks |
| 3 | **Cheaper models (Sonnet 5.5, Haiku 5.5)** | Cost per run is $0.61 on Opus 5.5; the course grades resource efficiency | ~$3–8 | The quality/cost trade-off: can a smaller model write rules as good? |
| 4 | **Precision-first playbooks: done (analysis 6)** | Broad catch-all rules lower precision (3vun 43%) | free | Dropping weak rules does not help (56% / 64%); one pick per moment does: humans 55% → 69% precision, recall 68% → 57% |
| 5 | **Fairer comparison for slow traders: done (analysis 7)** | 36–37% of their buys set aside; even XGBoost is weak on them (63%, 54%); skipped coins are matched by age on one side only and must have traded in the last 60 s | 1,684 Dune credits | A wider pool brings back few buys (36% → 25% set aside at best) and makes the comparison easier; matching skipped coins to the bought coins' age and activity is the next try |
| 6 | **Candidate features, one at a time** | The human gap (about 30% of buys unexplained even by XGBoost) may be information we have not collected; 17 candidates below | from free to heavy Dune; each tested with XGBoost first | Which information, if any, explains more of human buying |
| 7 | **Stability over time** | Strategies drift; we hold out random weeks | free for XGBoost; ~$ for the agent | Train on early weeks, test on late weeks; how fast a playbook goes stale |
| 8 | **More runs and split seeds** | Two runs differ by up to 14 points of precision; some ablation effects are that size | ~$20–40 | Firm ablation conclusions for 3pwx, fhbh, tried |
| 9 | **Exit rules** | A strategy is also when it sells; for decu, the edge was in exits | larger: sell-moment features | The other half of the playbook |
| 10 | **Sniper launch-block artifact** | The agent flagged it: only 29 of ~29,500 skipped coins were in their launch block | Dune, small | Fair comparison for snipers (the bot is already explained, so low priority) |
| 11 | **Fill Dune's gaps from the chain** | Dune misses a newer transaction format: 5% and 7.5% of buys for tried and sneakky | RPC reads, moderate | The two roster wallets complete |
| 12 | **User study (proposal extension)** | Is a playbook more useful to a trader than a SHAP explanation of XGBoost? | participants' time | Evidence about usefulness, not only accuracy |

### Not worth it (tested, or ruled out)
- More market-relative columns (analysis 4).
- Longer playbooks: a 16-rule translation of XGBoost does no better than the agent's 4–6 rules (analysis 2).
- The trader's own state at the moment (recent profit, how busy it is): identical for every coin of a
  moment, so it cannot separate the bought coin from the skipped ones.
- More off-chain or social columns: hiding descriptions and links changed nothing consistent, and XGBoost
  moved by at most two points without them; on decu, social features added nothing.

## Candidate features (try one at a time, then fill in Status)

The rule for every candidate: it must be **as it was at the moment** of the buy. Counts fetched today
(followers today, Telegram members today, a site's current state) reflect what happened later and leak;
use sources with timestamps. A set that is the same for every coin of a moment (time of day, the
wallet's own state, how busy the market is) cannot separate the bought coin from the skipped ones.

### How to test a candidate
1. Build `data/final/<wallet>_<set>.csv` for the human wallets: `decision_id`, `coin`, then the new
   columns (see `src/collect/market_rank.py` for an example).
2. `python -m study.feature_test --set <set>` (add `--since YYYY-MM-DD` when the source covers only part of
   the window). It reports, per wallet: XGBoost picks and precision at the agent's recall without and with
   the set, the shuffled-label test with the set (must stay near 9%), and how well each new column alone
   separates bought from skipped coins. Output: `results/feature_test_<set>.md`.
3. Only if XGBoost gains (a point or more of precision at the agent's recall, on most wallets), add the
   columns to the study (`docs/data_columns.md`, a `GROUPS` entry in `src/study/data.py`) and rerun the agent
   on the human wallets (about $5).
4. Record the result in the table below and in Follow-up analyses above.

### Off-chain, with timestamps

| # | Set | What it adds | Source | Coverage | Cost | Why it might matter | Status |
|---|---|---|---|---|---|---|---|
| F1 | `tweet` | For a coin linked to a tweet: the author's followers and verified type at the time, post kind (post, reply, quote, repost), image or video attached, text length, which trader feeds showed it (J7, Uxento, RapidLaunch), seconds from the post reaching the feeds to the coin's launch, whether the coin's name or ticker appears in the post | the J7 / Uxento / RapidLaunch feed archive recorded live (`social-export.tgz` in the original working folder, 1.3 GB) | tweet-linked coins, moments from Oct 3 (test with `--since 2026-10-03`) | free, local | Most human buys link a specific tweet (3pwx: 92% of buys vs 37% of skipped coins); a trader judges the author's reach first, and we have only the handle | **tested 2026-11-02: no gain.** Oct 3–21, human wallets with 30+ held-out buys: XGBoost precision at the agent's recall 63.2% → 62.9%, picks 74.4% → 73.9%. Found 11,343 of the 25,651 linked posts in the feeds |
| F2 | `engagement` | Likes, reposts and views of the linked post before the moment | the same archive's `update` records, if they carry counts (check first) | as F1 | free, local | Hot posts spawn the coins people chase | **tested: no gain.** 63.2% → 63.0% (the counts exist for few posts: 2,060 updates) |
| F3 | `calls` | Public Telegram call channels that posted the coin's address before the moment: how many, their size, minutes since the first call | Telegram API (Telethon) over a list of ~50–100 public Solana call channels; messages are timestamped | the whole window | free API; about a day of setup | Callers are a main way people find coins; nothing like it is in the data | **not tested (our decision, 2026-11-02):** needs a personal Telegram account and login; every other social source (tweet author and reach, engagement, influencer wallets and their FOMO trades) added nothing, so little was expected. The code is in `collect.candidates.calls`, never run |
| F4 | `kol` | A larger list of known wallets (public KOL leaderboards: kolscan, GMGN, Cielo), applied to the buyer addresses we already have (`who_buyers_30s`, `who_first_buyers`, `lead_*_wallet`) | public lists; local recompute | the whole window | free | People copy KOLs by eye; our known list has five wallets. Pick the list without looking at our wallets' results | **tested: no gain.** Roster of 185 FOMO-app traders: precision at the agent's recall 70.8% → 70.3%, picks 78.4% → 78.5%. Also tested: their FOMO-app trades as shown live in J7's feed (`fomo_feed`, 380 coins), 63.2% → 63.0% |
| F5 | `dex_paid` | Whether the coin had a paid DexScreener profile, boost or ad before the moment | DexScreener's orders endpoint (each order has a payment time) | the whole window; 60 requests a minute, so the slow traders first (5yrg, pxgq, sneakky) or a sample of moments | free, slow | "Dex paid" is a standard filter for coins minutes to hours old: the slow traders, where we do worst | **tested 2026-11-02 (tried, sneakky, 5yrg): no gain.** 20,570 coins asked (about 5.5 h at 60 requests a minute); 2,513 had a paid order, nearly all paid profiles. Over 3 seeds, precision at the agent's recall 71.5% → 71.3% (5yrg +1.6, tried −1.5, sneakky −0.7). A profile paid before the moment: 31% of bought coins vs 5% of skipped (alone AUC 0.63), but XGBoost already sees what comes with it (older, busier coins). An order counts from its payment time whatever its status now (approval or cancellation came later; 72 of 2,865 orders were cancelled). Not extended to pxgq and 3vun: 90,529 more coins, about 26 h |
| F6 | `replies` | Comments on the coin's pump.fun page before the moment: count and distinct commenters | pump.fun's site API (it refused scripts before: check access first) | the whole window, if accessible | free | Comment activity is visible on the coin page people look at | **not obtainable:** pump.fun's site turns scripts away (Cloudflare check, HTTP 403) |
| F7 | `livestream` | Whether the creator was livestreaming at the moment | pump.fun's site API (history may not be kept: check first) | unknown | free | Streams draw buyers to a coin | **not obtainable:** same as F6 |
| F8 | `themes` | The name's and description's theme (animal, politics, celebrity, AI, Chinese-language, brand, ...) and description phrases (community takeover, dev promises) | clusters of the name embeddings we have (free), or labels from a small LLM | the whole window | free to ~$10 | XGBoost cannot read text; this says whether themes matter at all | **tested 2026-11-02: no gain.** Free (40 clusters of the existing name embeddings, learned on the week before the window, plus text flags). Precision at the agent's recall 70.8% → 70.5%, picks 78.4% → 77.1%: the 40 theme categories mostly add noise. Bought coins less often had all-caps names (9% vs 22%); no flag separates well alone (best AUC 0.56) |
| F9 | `image` | Image reused from an earlier coin (perceptual hash), same image as the tweet's, visual theme (CLIP clusters) | the images step (several GB per wallet) | the whole window | hours of download, local compute | Copies reuse images; low priority, since hiding the off-chain columns changed little | **tested 2026-11-02 (tried, sneakky, 5yrg): no gain.** 19,792 of 20,435 images fetched. Precision at the agent's recall 71.5% → 71.2% over 3 seeds. Bought coins rarely reused an earlier coin's image (0.15 earlier copies vs 0.85 for skipped coins), but the name-copy columns already flag copycats |
| F10 | `website` | The website's domain registered before the launch (WHOIS creation date) | WHOIS | coins with a website | free, slow | A real site signals effort; low priority | **tested 2026-11-03 on all 9: a gain on the slow traders only, under the bar overall.** 25,107 domains looked up in the public RDAP records. Over 3 seeds, precision at the agent's recall 70.9% → 71.8% (+0.9): 5yrg 55.0 → 58.5, pxgq 57.9 → 61.7, 3vun 55.9 → 57.3; the fast traders barely move (decu +0.5, cented +0.3, 3pwx +0.1, truno −0.3); sneakky 71.4 → 71.6, tried 88.2 → 86.9 (41 buys). Up a point or more on 3 of 9 wallets, so no agent rerun. Most of it is the kind of link alone (`website_kind`, 71.5%), which XGBoost never saw (the link is free text) but the agent could read; the rest is the domain's age (`website_age`, 71.8%), which neither had. On the five slower wallets, bought coins had their own domain 51% of the time vs 28% of skipped coins, registered a median 2.3 days before launch vs 11.4 (within a day: 21% vs 7%). Domains first registered after the launch are rare and balanced (0.5% vs 0.4%), so today's records do not look ahead; the count of other coins on the same domain uses only the wallet's earlier moments (a first version counted all rows, which depend on later buys) |

### On chain, not yet collected (Dune)

| # | Set | What it adds | Cost | Why it might matter | Status |
|---|---|---|---|---|---|
| F11 | `bundles` | Launch-block buyers funded by one wallet, or by the creator, in the hour before ("bundle %" in trading terminals) | moderate to heavy (transfers into the launch buyers) | A standard terminal filter for avoiding rugs | **tested 2026-11-02: no gain.** About 205 credits for F11 and F12 together, every row (2 credits per 2,000 rows, far cheaper than feared). Precision at the agent's recall 70.8% → 70.7%, picks 78.4% → 78.1%. Bought coins had more launch buyers (4.1 vs 1.7) and more of them funded by one wallet (most sharing a funder 0.45 vs 0.21), but the launch activity is already in `launch_snipers` |
| F12 | `fresh` | Share of the coin's buyers whose wallets are under a day old | heavy (first activity of each buyer) | Another standard terminal filter | **tested: no gain.** 70.8% → 71.1%, picks 78.4% → 78.5%. The recent buyers of bought coins were *less* often new wallets (13% vs 21%), but how many recent buyers there were is already known |
| F13 | `dev_sold` | Whether, and how much, the creator had sold before the moment (now only approximated by the creator's share a minute apart) | small (creator sells of the row coins) | "Dev sold" is the first thing many traders check | **tested 2026-11-02: no gain.** About 208 credits for F13, F14 and F16 together (one query per 2,000 rows). Precision at the agent's recall 70.8% → 70.9%, picks 78.4% → 78.6%. Bought coins' devs had sold *less* often (30% vs 36%), a weak signal (alone AUC 0.53) |
| F14 | `snipers_left` | Share of supply the launch-block snipers still hold at the moment | dedicated query, moderate | Snipers dumping is a classic exit signal for buyers | **tested: no gain.** 70.8% → 71.2% with one XGBoost seed, but 70.9% → 70.8% over 3 seeds (`results/feature_test_snipers_left_seeds3.md`): the first lift was luck. Bought coins had more launch snipers (4.1 vs 1.7), which `launch_snipers` already carries |
| F15 | `smart` | Buyers among the 500 most profitable pump.fun wallets of the two weeks before the window (one query, 1.9 credits), found in the buyer addresses rows already have | small | Terminals show "smart money" counts | **tested: no gain.** 70.8% → 70.6%, picks 78.4% → 78.1% |
| F16 | `price_path` | 1- and 5-minute returns, volatility, time since the high, higher lows | lighter dedicated query, or a features rerun (~5,000 credits for the humans) | decu enters 8–11% below the running high after a burst of buying (tape study) | **tested: small but consistent.** 70.8% → 71.6% with one seed; over 3 seeds 70.9% → 71.6% (+0.7), up on 7 of 9 wallets, most for the slow traders (5yrg, 3vun +1.5; pxgq +1.3), truno −0.7 (`results/feature_test_price_path_seeds3.md`). The only candidate with a steady gain, still under the one-point bar for an agent rerun. Bought coins traded far more in the last 5 minutes (267 vs 58 trades) |
| F17 | `koth` | Whether the coin was pump.fun's "King of the hill" (the curve coin closest to graduating, on its front page) | ~125 credits, like the market ranks | Front-page exposure; expect little, since market ranks added nothing | **tested 2026-11-02: no gain.** 42 credits. Precision at the agent's recall 70.8% → 70.9%, picks 78.4% → 77.9%. Bought coins were king 0.1% of the time; mean board rank 20.0 vs 20.8 for skipped coins (21 = off the top 20). The 25 SOL floor admits every coin (launches start near 28 SOL), so the board is the top 20 curve coins by market cap |

### Tested, or already in the data
- **M1 `market`** (market rank by buyers and recent buys, active coins, copies of the name): tested, no gain
  (analysis 4).
- Already collected, so not candidates: exact and similar name copies (`trend_`, `meta_`, `vamp_`), the
  creator's history, holders and their shares, snipers and the dev's launch buy, known wallets, the tweet's
  age and its author's handle.

### Not obtainable, or cannot help
- Mentions of the coin on X before the moment: needs X's full-archive search (Pro tier, about $5,000 a month).
- Trending lists of DexScreener, GMGN or Axiom at the moment: no history is kept.
- Anything that is the same for every coin of a moment (see the rule above).

### Order to try
Cheapest and most likely first: F1 (local, free), F4 (free), F8 (free), F13 (small query), F5 (slow API,
for the slow traders), F3 (setup), F16 (Dune), then the heavy on-chain sets (F11, F12, F15); F6 and F7
only if pump.fun allows access; F9, F10, F14, F17 last.

## Suggested order before Dec 7
Slides first. Then 2 (free) and 1 (~$7), which strengthen the two main claims; then 3 if credit allows.
5, 6, 9 and 12 go in the report's future work.
