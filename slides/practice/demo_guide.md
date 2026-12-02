# How to run the demo

**What it is:** one command that runs our agent live on **tried**, a wallet that ships with the repo.
It takes **4 to 7 minutes** and costs about **$1**.

**The plan:** you start it at the end of slide 8. It runs by itself while Jason and Zhengze present.
After slide 20 you switch back to it, and it has finished. Then you show the class what it printed
(about 2 minutes).

---

## Before the day

- [ ] **Top up Claude.** On platform.claude.com, add credit under **Billing**, and check under
      **Settings → Limits** that the monthly limit allows about $15 more. That's the only paid service.
- [ ] **Do one test run** (the steps under "On the day", with `--max-turns 10` at the end of the
      command). It should end with a table and `Total: ... s`.
- [ ] **Record a backup video** of a full run: click on the terminal, press **Win+Alt+R** to start, and
      again to stop. The video goes to `Videos\Captures`.

---

## On the day: 30 minutes before

1. **Open Docker Desktop** and wait until it says it is running.
2. **Open PowerShell** and type:
   ```
   docker start trader-qdrant
   cd "C:\code\school\LLM FOR GENERATIVE MODEL\project\trader-strategy-agent"
   ```
3. **Make the text big**: press **Ctrl and +** a few times, and maximize the window.
4. **Type the demo command, but don't press Enter yet:**
   ```
   .venv\Scripts\python demo/app.py --sample
   ```
5. **Open the slides** in present mode on the same laptop.
6. **Turn on Do not disturb**, so no pop-ups show on the projector.
7. **Have the backup video ready**, paused at the end.

---

## During the talk

| When | What to do |
|---|---|
| **End of slide 8** | **Alt+Tab** to PowerShell → press **Enter** → check that text starts printing → **Alt+Tab** back to the slides → hand over to Jason |
| **Slides 9 to 20** | Nothing. It runs by itself. |
| **After slide 20** | **Alt+Tab** to PowerShell. If the last line says `Total: ... s`, it's done: start the demo part of your script. |

- **Still running?** Explain the lines already on the screen until it finishes. If that takes more
  than a minute, do slide 21 first and come back.
- **It crashed?** Say "This is a recording of a real run," and play the backup video.

---

## What to show

Scroll to the **top**, then go down. Point at four things:

1. **The leakage test** (in part 2): one line that says XGBoost, trained on shuffled answers, is at
   chance. It means our data doesn't give away the answer. Skip the tables around it.
2. **The tool calls** (part 3): one line per turn, like `turn 5: evaluate ($0.19)`. Point at one
   `compare`, one `leaders`, `train_xgb`, `suggest_checklist`, and the many `evaluate`s.
3. **The playbook table**: each sign, its points, and how often it's right on weeks the agent never
   saw. Read out the **one pick per moment** line: about 80%, where a guess gets 9%.
4. **Real buys** (at the bottom): under each sign, buys that show it, with a Solscan link. Code picks
   them from the data, so the model can't make them up.

> **Careful:** anyone can name a coin, and some names in that last part are rude. Scroll it quickly,
> and point at a line you've checked.

---

## If they ask

- **Why does it take so long?** It's about 20 rounds of the model thinking and testing about 17
  versions of the checklist. You'd do it once per wallet, for about a dollar.
- **Why are the numbers different from the slides?** This is one wallet and one run; the slides show
  the average over twelve wallets.
- **These buys lost money: is it a good trader?** tried is about break-even. The playbook explains which
  coins it picks, not whether they make money.
- **Can it run on any wallet?** Yes, but collecting a new wallet's data takes hours, so we demo on the
  one that ships with the repo.
- **What stops it from cheating?** It only sees the training weeks, through eight tools. A separate
  program scores it on hidden weeks after it's done.
