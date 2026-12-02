# Experiment log and what to explore next

What we tried after the main study, what each showed, and the ideas still worth testing, ranked. Every
number is on held-out weeks unless it says otherwise, and each comes with the command that produces it.
Main results: `results/evaluation.md` and `results/uncertainty.md`. Every system side by side:
`results/compare.md`.

## Where the study stands (2026-11-17)

One agent: Claude Opus 5.5 with eight tools. Its playbook is a checklist of up to twelve signs worth 1 to
3 points each, and fixed code sets the two cut-offs (`docs/study_design.md`). The table gives precision /
recall. *Each coin alone*: is this a coin the wallet buys? This is the proposal's metric. *One pick*: of
the coins at a moment, which one does it take? *XGBoost*: its precision when it is cut at the agent's
recall.

| Wallets | Weeks, scored | Busiest coin (no rules) | Single prompt | Rule learner (no LLM) | Agent | XGBoost |
|---|---|---|---|---|---|---|
| Bot (1) | held-out, each coin alone | — | 77% / 56% | 90% / 97% | 96% / 94% | 99% |
| Copytraders (2) | held-out, each coin alone | — | 71% / 81% | 92% / 91% | 95% / 92% | 99% |
| Humans (9) | held-out, each coin alone | — | 57% / 61% | 60% / 61% | 61% / 64% | 72% |
| Bot (1) | held-out, one pick | 54% / 54% | 73% / 74% | 99% / 99% | 99% / 99% | 100% |
| Copytraders (2) | held-out, one pick | 69% / 69% | 87% / 87% | 97% / 97% | 98% / 99% | 100% |
| Humans (9) | held-out, one pick | 52% / 53% | 66% / 66% | 70% / 68% | 70% / 69% | 83% |
| Humans (8) | after the study, each coin alone | — | 52% / 61% | 60% / 60% | 58% / 65% | 70% |
| Humans (8) | after the study, one pick | 50% / 51% | 60% / 61% | 67% / 66% | 69% / 68% | 80% |

Chance precision is about 9% (1 bought coin among ~11 per moment). XGBoost picks the bought coin among
the coins of its moment 99% of the time for the bot, 100% for the copytraders and 78% for the humans.

- **The agent** explains the bot and the copytraders almost fully and people about two thirds. Judging
  each coin alone, it leaves 6% of the bot's buys, 8% of the copytraders' and 36% of the humans'
  unexplained.
- **Against a single prompt** its F1 (precision and recall combined) is higher on 10 of 12 wallets, both
  ways of scoring (sign test p = 0.039), and most on the bots (analysis 8).
- **A rule learner with no language model** is about as accurate as the agent (analyses 11 and 12). The
  accuracy comes from the playbook's form and from testing on data; the LLM adds signs that no single
  column holds and the explanation in words.
- **On the weeks after the study** (21 October to 15 November) the scores stay close to the held-out ones
  and the systems keep their order (analysis 12).
- **XGBoost stays ahead on the humans** by 11 to 13 points of precision (analysis 1).
- **Ablations** (`results/uncertainty.md`): without the copy-trading columns the copy bot buek loses 19
  points of F1 judging each coin alone and 10 for one pick, the sniper bot 9qz7 17 and 6, and 3pwx 10 and
  11. Hiding descriptions and links has no consistent effect.
- **Cost:** $1.22 and about 6 minutes a run of the agent; the study's 72 Claude runs cost about $84 (12 of them in analysis 13).

## Follow-up analyses (done)

### 1. A playbook against XGBoost on the same question: readability costs 11 points for humans
`python -m study.rules_vs_model` → `results/rules_vs_model.md`

XGBoost's usual score (pick the bought coin among ~11) answers an easier question than a playbook. Made
to say yes/no per coin and set to the playbook's recall, each coin judged alone:

| | Agent P | XGBoost P at the agent's recall | XGBoost recall at the agent's precision |
|---|---|---|---|
| Bot | 96% | 99% | 98% |
| Copytraders | 95% | 99% | 98% |
| Humans | 61% | 72% | 81% |

The bots' checklists are within four points of the model; the humans' give up 11 points of precision.
For one pick per moment the humans' gap is 13 points (70% against 83%, `results/compare.md`).

### 2. Can a short list of rules hold what XGBoost knows? No
`python -m study.distill_test` → `results/distill_test.md`

XGBoost squeezed into a small decision tree of playbook size, each coin judged alone at the agent's
recall (humans, mean): XGBoost 72%; XGBoost as 8 rules 54%; as 16 rules 57%; 16 rules learned straight
from the trades 56%; **the agent's checklists 61%**. A checklist with points holds a little more than a
small tree: it is at or above the 16-rule translation on 8 of 9 wallets (pxgq is the exception, 34%
against 38%). Neither comes near the model, whose extra accuracy is spread over many small interactions
that do not fit in a dozen readable signs.

### 3. Do the playbooks buy recall by saying yes to everything? No
`results/rules_vs_model.md` (columns *says yes*, *yes per real buy*)

Judging each coin alone, the human playbooks say yes to 10% of coins when the wallets bought 9.1% (1.08
yes answers per real buy; saying yes to everything would give 11). Bots and copytraders: about 1.0. Per
human wallet it runs from 0.65 yes answers per real buy (tried) to 1.31 (5yrg).

### 4. Market-relative features: no gain (125 Dune credits)
`python -m collect.market_rank fetch` then `build`, then `python -m study.feature_test --set market` →
`results/feature_test_market.md`

Run on 2 November and not rerun. "The agent's recall" below is the playbooks' recall on that day, about
two thirds of each trader's buys. Today it is 64%, so a rerun gives slightly different numbers.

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

Run on 2 and 3 November and not rerun: "the agent's recall" is again the playbooks' recall on those days,
about two thirds of each trader's buys.

Is the ~30% of human buying that XGBoost misses information we had not collected? We listed what a trader
could have seen at the moment and we could still get with timestamps, on chain and off, built each as of
the moment, and gave it to XGBoost. Precision at the agent's recall, human wallets, without → with:

| Set | Without → with | Note |
|---|---|---|
| `website` (own site, domain age) | 70.9 → 71.8 | 9 wallets, 3 seeds; +1.4 to +3.8 on 5yrg, pxgq and 3vun, little or nothing on the others |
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

### 6. One pick per moment against each coin alone: humans 61% / 64% → 70% / 69%
`python -m study.evaluate` → `results/evaluation.md` (both ways of scoring, per wallet)

A wallet buys one coin at each moment. Judged coin by coin, a checklist can say yes to several coins of
a moment, or to none. So every playbook also answers a second question: of the coins at this moment,
which one does the wallet take? It takes the top-scoring coin, if that coin's score reaches a second
cut-off, which fixed code sets on the training weeks. Precision / recall on held-out weeks:

| Wallets | Each coin alone | One pick per moment | Busiest coin of the moment, no rules |
|---|---|---|---|
| Bot | 96% / 94% | 99% / 99% | 54% / 54% |
| Copytraders | 95% / 92% | 98% / 99% | 69% / 69% |
| Humans | 61% / 64% | 70% / 69% | 52% / 53% |

- For eight of the nine humans the one-pick F1 is 4 to 17 points above the F1 of judging each coin
  alone. pxgq is the exception: 32 both ways.
- The signs do the choosing. Taking the busiest coin of each moment, with no rules, is right 52% of the
  time for the humans (analysis 12).
- One pick answers "which coin did he pick, given that he bought one then". It compares a coin with the
  study's sample of about ten comparable coins, not with everything on the trader's screen, and it does
  not say when a wallet buys at all.

### 7. A wider comparison set for the slow traders: few buys back, and an easier comparison (1,684 Dune credits)
`experiments/config_slow_traders.toml`, then `python -m study.rescore --data <folder>` → `results/wider_set.md`

The four slow traders' study weeks collected again with skipped coins up to 3 days old (study: 1 day) and
quiet up to 15 minutes (study: 60 s); the bought coins are the same. Playbooks scored as submitted;
XGBoost refitted. Agent P and R are for each coin judged alone.

| Wallet | Set aside | New skipped coins older or quieter than any in the study | Agent P | R | Agent, one pick P / R | Recovered buys the playbooks say yes to | XGBoost picks |
|---|---|---|---|---|---|---|---|
| 5yrg | 36% → 25% | 67% | 46% → 71% | 60% → 56% | 66% / 59% → 78% / 66% | 28% of 166 | 63% → 76% |
| pxgq | 37% → 32% | 48% | 34% → 47% | 30% → 28% | 34% / 30% → 44% / 37% | 19% of 319 | 54% → 61% |
| tried | 29% → 26% | 49% | 81% → 90% | 52% → 46% | 81% / 79% → 84% / 78% | 0% of 6 | 93% → 91% |
| sneakky | 29% → 23% | 72% | 64% → 86% | 83% → 80% | 78% / 78% → 92% / 92% | 33% of 21 | 84% → 95% |

- Few buys come back. What stays set aside is mostly not about the window: coins with no launch on record
  (8–12% of every wallet's buys), buys before any recorded trade (13% of pxgq's), coins older than 3 days
  (7–13% for 5yrg, sneakky, tried).
- Precision rises, but not because the playbooks explain more: about half to two thirds of the skipped
  coins are now older or quieter than anything the study compared with, and those are easy to reject.
- The recovered buys are a separate habit: the playbooks, written without them, say yes to 28% of 5yrg's
  and 19% of pxgq's.
- Not run: the agent on this set (about $5 for one run per wallet). Its precision would be on an easier
  comparison and not comparable with the study's. A fair set would draw skipped coins to match the bought
  coins' age and activity.

### 8. The agent against a single prompt: higher F1 on 10 of 12 wallets, most on the bots (about $12)
`python -m study.agent --wallet <name> --mode single-prompt`, then `python experiments/evaluate.py` →
`results/uncertainty.md`

The single prompt is the same model with the same instructions and no tools. It sees 40 buy moments drawn
at random (seeded) from the training weeks, each with its skipped coins (about 440 rows), and writes the
same kind of checklist in one reply. The same code sets its cut-offs, and the same judge scores it. The
table at the top has both systems by kind of wallet.

- F1: the agent is higher on 10 of 12 wallets, both ways of scoring (+8.7 points judging each coin alone,
  +6.9 for one pick; sign test p = 0.039, Wilcoxon p = 0.021). Judging each coin alone, its precision is
  higher on 8 of 12 and its recall on 9 of 12.
- The gain is largest on the bot and the copytraders: +17 to +30 points of F1 judging each coin alone, +11
  to +25 for one pick. The `leaders` tool shows whom they copy, which 40 moments in a prompt do not.
- On the humans the gain is small. For one pick the agent is ahead on seven of nine; the single prompt is
  ahead on tried and sneakky, the two wallets with the fewest held-out buys (41 and 58).
- On the weeks after the study the agent is ahead on all 11 wallets that can be tested (analysis 12).

### 9. How the agent worked: 24 turns and 17 tests a run
`python -m study.run_audit` → `results/run_audit.md`

Read from the saved tool calls of its 24 full runs:

- It used 24 of its 40 turns on average (39 at most) and $1.22 of its $5 ($1.98 at most), in 6 minutes.
- A run makes 31.5 tool calls: 16.6 tests of a checklist (`evaluate`), 5.9 `compare`, 2.7 `add_feature`,
  2.2 `sample_examples`, and one each of `leaders`, `similar_launches`, `train_xgb` and
  `suggest_checklist`.
- It calls `train_xgb` once a run, as its third to sixth tool call and always before its first test.
  After that it reads the model's view in every test, which reports where XGBoost disagrees with the
  checklist's picks.
- In 265 of 375 cases a test is followed at once by another test, with nothing looked at between.
- 20 of its 53 requests for example rows ask for skipped coins only, the rows that show why a sign says
  yes too often.
- A submitted playbook has 9.0 signs and 2.7 added features on average.
- Over all 48 agent runs, the ablations included, it made 1,527 tool calls, 820 of them tests.

The code around the agent is checked. Tests confirm that no tool returns a held-out row or a hidden
column, and that the validation weeks stay apart from the rows the agent explores. Stored scores come out
the same when playbooks are scored again, and XGBoost on shuffled labels stays at chance (3% to 13%).

### 10. Is XGBoost a fair ceiling? Yes
`python -m study.model_check` → `results/model_check.md`

| Check (humans) | Picks the bought coin |
|---|---|
| The study's settings (300 trees, depth 4) | 78.4% |
| Shallower, deeper and larger models; a ranking objective | 78.1% to 79.6% |
| Also given the launch tool and the quote token | 78.5% → 78.7% |
| Also given the agent's own features | 78.5% → 78.4% |

XGBoost reads about 100 numeric and yes/no columns. Names, addresses, links and the launch tool are
text, which only the agent reads. Other settings or more columns move it by about a point at most. The
exception is 3pwx: +3.6 points with the launch tool, the quote token and the agent's features, among them
its list of the wallets 3pwx follows.

### 11. A rule learner with no language model: about as accurate as the agent
`python -m study.checklist` → `results/checklist.md`

The simplest learner of readable rules we could write. For each numeric column it takes one round
threshold, a *sign* such as "10 or more holders". It adds signs one at a time, up to ten, each time the
one that most improves how the count of signs ranks the training rows. A coin's score is the number of
signs it shows, and fixed code sets the cut-offs on the training weeks. Its checklist is also the agent's
starting point (the `suggest_checklist` tool).

Humans: 60% / 61% judging each coin alone and 70% / 68% taking one pick (the agent: 61% / 64% and 70% /
69%). Bots and copytraders: 90–92% / 91–97% judging each coin alone, 97–99% / 97–99% taking one pick.

### 12. The agent beside its baselines, on held-out weeks and on weeks after the study (about $29)
`python experiments/run_study.py` (the agent twice per wallet), then
`python -m study.compare --later <folder>` → `results/compare.md`

The agent has four parts beyond its exploring tools:

1. **A points checklist.** Up to 12 signs worth 1 to 3 points; a coin's score is their sum. Fixed code
   sets two cut-offs: the score at which a coin counts as a buy, and the score at which the top coin of a
   moment is taken.
2. **Validation weeks.** About a fifth of the training data, in whole weeks, is hidden from the exploring
   tools. Every test reports both scores, and a change is kept only if the hidden weeks improve.
3. **A starting point to beat:** the rule learner's checklist (the `suggest_checklist` tool).
4. **XGBoost's view after every test:** how often the model picks the bought coin where the checklist
   was wrong, and which columns separate its wrong picks from its right ones.

A run takes 24 turns and 17 tests, for $1.22 and 6 minutes. The single prompt and the rule learner write
the same kind of checklist and the same code sets their cut-offs, so the systems differ only in how the
signs are found. The agent's F1 against each: wallets where it is higher, mean gap in points, sign test.

| Agent against | Held-out, each coin alone | Held-out, one pick | Later weeks, each coin alone | Later weeks, one pick |
|---|---|---|---|---|
| Single prompt | 10 of 12, +8.7, p = 0.039 | 10 of 12, +6.9, p = 0.039 | 11 of 11, +10.5, p < 0.001 | 11 of 11, +10.3, p < 0.001 |
| Rule learner | 9 of 12, +1.7, p = 0.15 | 6 of 12, +0.3, p = 1.0 | 7 of 11, +1.5, p = 0.55 | 6 of 11, +1.5, p = 1.0 |

- **The later weeks** (21 October to 15 November 2026, collected after the study for about 3,600 Dune
  credits) are the clean test: nothing in the study had seen them, while we looked at held-out scores
  during development. The scores stay close. Humans, one pick: 69% / 68%, against 70% / 69% on the
  held-out weeks; each coin alone 58% / 65%, against 61% / 64%. The bot's and the copytraders' one pick
  is right 98% of the time. The largest change is the sniper bot's recall judged coin by coin, 94% → 85%.
  Tried is left out there (3 buys).
- **The rule learner is about as accurate as the agent.** So the accuracy comes from the form of the
  playbook (points that add up, cut-offs set by code, one coin per moment) and from testing on data, not
  from the language model.
- **What the LLM adds:** signs that no single column holds (for 3pwx, the wallets it follows, as a
  3-point sign; one-pick F1 75 against the learner's 64), the trader described in words, and caveats.
- **The signs do the choosing.** Taking the busiest coin of each moment, with no rules, is right 52% of
  the time for the humans, against 70% for the agent's playbooks.
- **Limits.** XGBoost still leads on people (83% precision at the same recall, against 70%). pxgq is
  explained by no system (one-pick F1 32). Of the agent's parts only the starting
  checklist was tested alone (analysis 13). On people the
  agent loses about 6 points of F1 between its training weeks and the held-out weeks and the rule learner
  4 to 6 (`results/compare.json`), so that fall comes from weeks that differ, and the validation weeks did
  not remove it.

### 13. The agent without the rule learner's starting checklist: about the same ($13.60)
`python -m study.agent --wallet <name> --no-starter` for each wallet, then
`python -m study.no_starter --later <folder>` → `results/no_starter.md`

Does the agent match the rule learner only because it starts from its checklist? No. One run per wallet
without the `suggest_checklist` tool, everything else the same. F1, mean over wallets:

| | Single prompt | Rule learner | Agent, no starting checklist | Agent |
|---|---|---|---|---|
| Held-out, one pick | 69.8 | 76.4 | 76.1 | 76.7 |
| Held-out, each coin alone | 61.0 | 68.0 | 69.1 | 69.7 |
| Later weeks, one pick | 65.9 | 74.7 | 74.7 | 76.2 |
| Later weeks, each coin alone | 58.7 | 67.8 | 67.2 | 69.2 |

- Against the rule learner: ahead on 6 of 12 for one pick, 9 of 12 each coin alone (p = 0.15).
- Against the full agent: ahead on 5 of 12 both ways; 5yrg drops most (one pick 62 → 56, later 48 → 34).
- Against the single prompt: 9 of 12 for one pick (p = 0.15), 10 of 12 each coin alone (p = 0.04), 10 of
  11 on the later weeks for one pick (p = 0.01).
- 3pwx: it found a list of eight wallets to follow without help (one-pick F1 73, the learner 64).
- One run per wallet, so a small gain from the starting checklist cannot be ruled out.

### Earlier, on decu only (before the main study; notes in the original working folder)
- Social features (tweet text, author activity) added nothing to the model; the tweet's age and whether
  the wallet had bought from the tweet's author before did help the rules.
- "Model picks, rules explain": XGBoost as the picker reached 78% precision at 82% recall on decu;
  the rules then serve as the explanation.
- Rules as trades: coins the rules flag returned +10% mean (−37% median) 5 minutes later; decu's own picks
  among them +30% mean. His edge was selection beyond the rules, and his exits.

### Data decisions along the way (each in the report or `docs/study_design.md`)
Set-aside rule for moments no skipped coin could resemble; held-out top-up for wallets whose buys bunch
into a few weeks; two wallets excluded (a creator bot;
a wallet with 63 buys and 17% missing from Dune).

## Runs kept for the record

`results/<wallet>/superseded-*` holds runs from development: an earlier form of the playbook (3 to 8
yes/no rules, a coin being a yes when any rule fired) and earlier single-prompt runs. No table or figure
reads them. `python -m study.agent --wallet <name> --version 1` still runs that form.

## What to explore next (ranked)

Rank weighs what each would show for the report and presentation against its cost. The Dune plan ends
about Nov 23, 2026, so anything that needs new data has to be collected before then.

| # | Idea | Why (evidence) | Cost | What it would show |
|---|---|---|---|---|
| 1 | **The agent's other parts alone: validation weeks, XGBoost's view after each test** (the starting checklist: done, analysis 13) | The starting checklist does not carry the accuracy, so one of the others, or the form itself, does | ~$15 per part (12 runs) | Which part carries the gain over the single prompt |
| 2 | **Would following a playbook make money?** | The `after_` columns (price 5 min and 1 h later) are already collected; never computed for the final playbooks | free | Practical impact: whether the rules pick coins that go up, against all skipped coins and against the wallet's own picks |
| 3 | **How copy traders filter** | The copy bot buek buys right behind cented on only 231 of 7,405 big buys (3.1%), and its playbook lists "why some leader buys are skipped" as an open question (the two playbooks under `results/buek/agent-20261117-*`). Our moments compare a buy with other coins, not with the leader buys the wallet let pass | Dune: the pre-buy columns for a sample of the followed wallets' buys | The filter: which buys of the wallets it follows a copy trader copies, and which it skips |
| 4 | **Cheaper models (Sonnet 5.5, Haiku 5.5)** | Cost per run is $1.22 on Opus 5.5; the course grades resource efficiency | under $15 per model (12 runs) | The quality/cost trade-off: can a smaller model write signs as good? |
| 5 | **Precision-first playbooks: done (analyses 6 and 12)** | A wallet buys one coin at a moment; judged coin by coin, a playbook cannot use that | free | One pick per moment is part of every playbook: humans 70% / 69%, against 61% / 64% judging each coin alone |
| 6 | **Fairer comparison for slow traders: done (analysis 7)** | 36–37% of their buys set aside; even XGBoost is weak on them (63%, 54%); skipped coins are matched by age on one side only and must have traded in the last 60 s | 1,684 Dune credits | A wider pool brings back few buys (36% → 25% set aside at best) and makes the comparison easier; matching skipped coins to the bought coins' age and activity is the next try |
| 7 | **Candidate features, one at a time** | XGBoost itself picks the humans' bought coin only 78% of the time; what is missing may be information we have not collected; 17 candidates below | from free to heavy Dune; each tested with XGBoost first | Which information, if any, explains more of human buying |
| 8 | **Stability over time: done in part (analysis 12)** | Strategies drift; we hold out random weeks | about 3,600 Dune credits | Every finished playbook scored on the four weeks after the study: scores stay close to the held-out ones. Not done: how fast a playbook goes stale over months |
| 9 | **More runs and split seeds** | Two runs on one wallet differ by up to 8 points of F1 (3pwx); some ablation effects are that size | ~$15 per extra run of one condition on all 12 wallets | Firm ablation conclusions for 3pwx, sneakky and tried |
| 10 | **Exit rules** | A strategy is also when it sells; for decu, the edge was in exits | larger: sell-moment features | The other half of the playbook |
| 11 | **Sniper launch-block artifact** | The agent flagged it: only 29 of ~29,500 skipped coins were in their launch block | Dune, small | Fair comparison for snipers (the bot is already explained, so low priority) |
| 12 | **Fill Dune's gaps from the chain** | Dune misses a newer transaction format: 5% and 7.5% of buys for tried and sneakky | RPC reads, moderate | The two roster wallets complete |
| 13 | **User study (proposal extension)**; so far only informal feedback: four manual traders read decu's playbook and said it helped them adjust their filters | Is a playbook more useful to a trader than a SHAP explanation of XGBoost? | participants' time | Evidence about usefulness, not only accuracy |

### Not worth it (tested, or ruled out)
- More market-relative columns (analysis 4).
- Longer lists of separate yes/no rules: XGBoost translated into 16 rules reaches 57% precision at the
  agent's recall, below the agent's checklists at 61% (analysis 2).
- The trader's own state at the moment (recent profit, how busy it is): identical for every coin of a
  moment, so it cannot separate the bought coin from the skipped ones.
- More off-chain or social columns: hiding descriptions and links changed nothing consistent, and XGBoost
  moved by at most two points without them; on decu, social features added nothing.

## Candidate features (try one at a time, then fill in Status)

The rule for every candidate: it must be **as it was at the moment** of the buy. Counts fetched today
(followers today, Telegram members today, a site's current state) reflect what happened later and leak;
use sources with timestamps. A set that is the same for every coin of a moment (time of day, the
wallet's own state, how busy the market is) cannot separate the bought coin from the skipped ones.

The statuses below are from 2 and 3 November and were not rerun: "the agent's recall" in them is the
playbooks' recall on those days, about two thirds of each trader's buys (today 64%).

### How to test a candidate
1. Build `data/final/<wallet>_<set>.csv` for the human wallets: `decision_id`, `coin`, then the new
   columns (see `src/collect/market_rank.py` for an example).
2. `python -m study.feature_test --set <set>` (add `--since YYYY-MM-DD` when the source covers only part of
   the window). It reports, per wallet: XGBoost picks and precision at the agent's recall without and with
   the set, the shuffled-label test with the set (must stay near 9%), and how well each new column alone
   separates bought from skipped coins. Output: `results/feature_test_<set>.md`.
3. Only if XGBoost gains (a point or more of precision at the agent's recall, on most wallets), add the
   columns to the study (`docs/data_columns.md`, a `GROUPS` entry in `src/study/data.py`) and rerun the agent
   on the human wallets (about $11).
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
Slides and the demo rehearsal first. Then 2 (free), and 1 or 3 if credit allows. 5, 6, 9 and 12 go in the
report's future work.
