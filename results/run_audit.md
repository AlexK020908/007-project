# How the agent worked

Read from run.json and tool_calls.jsonl of every full run (no column group hidden). The agent is Claude
Opus 5.5 at high effort, with 40 turns and $5 a run at most.

| | the agent |
|---|---|
| Runs | 24 |
| Turns used, mean (most; 40 allowed) | 24.2 (39) |
| Dollars spent, mean (most; $5 allowed) | $1.22 ($1.98) |
| Minutes, mean | 6.1 |
| Tool calls a run | 31.5 |
| … `compare` | 5.9 |
| … `leaders` | 1.0 |
| … `sample_examples` | 2.2 |
| … `similar_launches` | 1.0 |
| … `add_feature` | 2.7 |
| … `train_xgb` | 1.0 |
| … `suggest_checklist` | 1.0 |
| … `evaluate` | 16.6 |
| `train_xgb`: calls in all | 24 |
| … the first one is tool call number (median) | 3 |
| … made after the agent had added a feature | 1 |
| … made after the agent had tested a checklist | 0 |
| A test followed at once by another test, nothing looked at between | 265 of 375 |
| `sample_examples` calls; of them asking for skipped coins only | 53; 20 |
| Features in the submitted playbook | 2.7 |
| Signs in the submitted playbook | 9.0 |

Every test (`evaluate`) also reports how often XGBoost picks the bought coin where the checklist went
wrong, so the agent reads the model's view at each test, not only when it calls `train_xgb`.

Over all 48 agent runs, the runs with a column group hidden included: 1527 tool calls (`evaluate` 820, `compare` 276, `add_feature` 121, `sample_examples` 117, `train_xgb` 49, `suggest_checklist` 49, `leaders` 48, `similar_launches` 47).

## From the weeks it wrote on to the held-out weeks

Precision / recall, means over runs. The training weeks include the validation weeks.

| scored | wallets | training weeks | held-out weeks | change in precision, recall (points) |
|---|---|---|---|---|
| each coin alone | people | 62% / 74% | 61% / 64% | -1.3, -9.5 |
| each coin alone | bots | 96% / 94% | 95% / 93% | -0.2, -0.9 |
| one pick per moment | people | 76% / 75% | 70% / 69% | -5.5, -6.1 |
| one pick per moment | bots | 98% / 99% | 98% / 99% | -0.1, -0.0 |
