# The demo: how to run it, and what to say

The demo is one command that runs the real agent on **tried**, the wallet that ships with the repo. It
takes **4 to 7 minutes** and costs about **$1**. You start it at the end of slide 8, Jason and Zhengze talk
over it, and you come back to it after slide 20. By then it has finished, and you walk the class through
what it printed (the script's "Demo" part, about 2 minutes).

## 1. The night before

1. **The API key works and has budget.** In PowerShell, from the repo folder:
   ```
   cd "C:\code\school\LLM FOR GENERATIVE MODEL\project\trader-strategy-agent"
   .venv\Scripts\python demo/app.py --sample --max-turns 10
   ```
   It should end with a playbook table and `Total: ... s`. If it says the key was refused or the usage
   limit was reached, fix that at platform.claude.com (API keys; Settings → Limits).
2. **Make the backup recording now** (see section 5). If the live run fails on the day, this saves you.
3. **Charge the laptop**, and check that the HDMI or USB-C adapter for the room works with it.

## 2. Thirty minutes before you present

1. **Start Docker Desktop**, wait until it says it is running, then in PowerShell:
   ```
   docker start trader-qdrant
   ```
   It prints `trader-qdrant`. This is the vector index that the `similar_launches` tool searches. If it
   is down, the demo still finishes (that tool reports an error and the agent carries on), but start it.
2. **Open one PowerShell window** for the demo and make it readable from the back of the room: press **Ctrl and +**
   (or Ctrl + mouse wheel) a few times, and maximize the window. Check it from the back of the room once.
3. **Go to the repo folder and type the command, without pressing Enter:**
   ```
   cd "C:\code\school\LLM FOR GENERATIVE MODEL\project\trader-strategy-agent"
   .venv\Scripts\python demo/app.py --sample
   ```
4. **Open the slides** in present mode on the same laptop, and practise switching between the slides
   and the terminal with **Alt+Tab**.
5. **Turn off notifications** (Windows: Focus / Do not disturb) so nothing pops up on the projector.

## 3. During the talk

| When | What you do |
|---|---|
| End of slide 8, before you hand over | Alt+Tab to the terminal, press **Enter**, check that `== 1. The wallet` appears, Alt+Tab back to the slides. Hand over to Jason. |
| Slides 9–20 | Nothing. It runs on its own while Jason and Zhengze talk (about 7 minutes). |
| After slide 20 (Zhengze hands back) | Alt+Tab to the terminal. If it ends with `Total: ... s`, it finished: start the demo part of the script. |

**If it is still running** when you get there: talk through the tool calls already on screen (the script
says what each one is) until the playbook prints. If it needs more than a minute, do slide 21 first
and come back to it. **If it failed:** say "This is a recording of a real run", and play the backup.
Always say it's a recording.

## 4. What is on the screen, and where to point

Scroll **up** to the top first, then down as you talk. The run prints four numbered steps:

**`== 1. The wallet`**: one line: the sample data is in place.

**`== 2. XGBoost baseline`**: several tables. Don't read them. Point at one line only:
> **Leakage test:** trained on shuffled answers, the same model gets AUC 0.45 and picks the bought coin 0.05 of the time.

That's the shuffled-label check: with the answers shuffled, XGBoost is at chance, so the columns don't
leak the answer. Then scroll past the tables.

**`== 3. The agent`**: one line per turn, with the tools it called and the cost so far:
```
  turn 1: compare, leaders  ($0.01)
  turn 2: train_xgb, suggest_checklist  ($0.06)
  turn 3: compare, sample_examples  ($0.09)
  ...
  turn 5: evaluate  ($0.19)
  ...
  turn 18: end_turn  ($0.83)
  scoring the playbook on held-out time
```
Point at one of each kind as the script names them: `compare`, `leaders`, `train_xgb` and
`suggest_checklist`, then the many `evaluate` lines. `end_turn` means it submitted. Only then does the
judge score it on the held-out weeks ("scoring the playbook on held-out time").

**Then the playbook**: first one sentence in the agent's own words, then the table:
```
  sign                  points  precision  recall  what it says
  hot_30s                    2        47%     85%  5+ SOL bought in last 30s
  many_holders               1        34%     95%  20+ holders
  ...
  a score of 7 or more                72%     56%  each coin judged alone
  one pick per moment                 81%     85%  the top-scoring coin of each moment ...
```
Point at a sign, its points, and its precision and recall on weeks the agent never saw. Then the two
bottom rows: the whole checklist, coin by coin, and one pick per moment. The **one pick** line is the
number to say out loud (around 80%, against 9% for a guess). The signs differ a little from run to run;
read whatever this run printed.

**Last, "What the signs caught"**: under each sign, real held-out buys with a Solscan link. This is where
the script says code picks them from the data, so none can be made up. Point at one link; you don't need
to open it.

**Careful: coin names are written by anyone who launches a coin, and some are crude** (one run showed
"I'm Gonna Cum"). Scroll through this part quickly and point at a line you've already checked.

## 5. The backup recording

Record one full run the night before:
- **Windows Game Bar:** focus the terminal, press **Win+Alt+R** to start and stop recording. The video
  goes to `Videos\Captures`.
- Run the same command as in section 2, and record until `Total: ... s`.
- Speed it up when you play it, or skip to the end: you only need the screen after it has finished.
  Have it open in a video player, paused at the end, before the talk starts.

## 6. Questions about the demo, and short answers

- **"Why does it take 5 minutes?"** It's about 20 turns of a large model thinking and testing about 17
  checklists. It's a one-off per wallet, about a dollar.
- **"Why are the playbook's numbers different from slide 13?"** This is one wallet, tried, and one run.
  Slide 13 is the mean over twelve wallets and two runs.
- **"The examples lose money: is this a good trader?"** tried is about break-even over the study. The
  playbook explains which coins it picks, not whether they make money; we didn't test profit.
- **"Is this live or prerecorded?"** Live (unless you had to use the backup: then say so).
- **"Can you run it on any wallet?"** Yes, with `--address <wallet>`, but collecting a new wallet's data
  takes hours and Dune credits, so we demo on the shipped sample.
- **"What stops it from cheating?"** It only sees the training weeks, through eight tools. Its code
  runs in a sandbox, and a separate program scores it on the held-out weeks after it submits.
