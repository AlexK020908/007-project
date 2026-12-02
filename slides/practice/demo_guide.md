# How to run the demo

One command runs our agent live on **tried**, a wallet that ships with the repo: **4 to 7 minutes, about $1**.
You start it at the end of slide 8, it runs while Jason and Zhengze present, and after slide 20 you
show what it printed (about 2 minutes).

## Before the day

- [ ] **Top up Claude:** platform.claude.com → **Billing** (credit) and **Settings → Limits** (about $15 more).
- [ ] **Test run:** the setup below, with `--max-turns 10` added. It should end with `Total: ... s`.
- [ ] **Backup video:** record a full run with **Win+Alt+R** (start and stop). It saves to `Videos\Captures`.

## Setup, before you present

1. **Docker Desktop:** open it, wait for "running".
2. **The search index:** in PowerShell, run `docker start trader-qdrant`. It prints `trader-qdrant` back.
3. **A PowerShell window** in the repo folder, text big (**Ctrl and +**), with the demo command typed but
   **not run**:
   ```
   cd "C:\code\school\LLM FOR GENERATIVE MODEL\project\trader-strategy-agent"
   .venv\Scripts\python demo/app.py --sample
   ```
4. **The slides** in present mode on the same laptop, so you can **Alt+Tab** between them and PowerShell.

**Also check:**
- **Internet:** the demo calls the Claude API.
- **Do not disturb** is on, so no pop-ups show on the projector.
- **The backup video** is open and paused.

## During the talk

| When | Do |
|---|---|
| **End of slide 8** | Alt+Tab → **Enter** → check text starts printing → Alt+Tab back → hand over to Jason |
| **Slides 9–20** | Nothing. It runs by itself. |
| **After slide 20** | Alt+Tab. If it ends with `Total: ... s`, it's done: start your demo part. |

- **Still running?** Talk about the lines on screen; if it needs over a minute, do slide 21 first.
- **Crashed?** Say "This is a recording of a real run," and play the backup.

## What to show

At the end it prints **`The whole run as one page: ...\demo.md`**. **Ctrl+click** that path to open it in VS
Code, then press **Ctrl+Shift+V** for the formatted view. It has everything below in order, plus a
**"What it said"** column: the agent's own one-line reason for each turn. Use it to practise, or show it
instead of the terminal on the day.

In the terminal, scroll to the **top**, then down:

1. **Leakage test** line: "With scrambled answers, XGBoost is at chance, so the data doesn't give the answer away."
2. **Turn lines** (`turn 5: evaluate ($0.19)`): "One round of the agent: the tools it used and the cost so far."
   Point at `compare`, `leaders`, then the many `evaluate`s (its tests).
3. **Playbook table:** "Each rule, its points, and how often it's right on weeks it never saw." Read the
   **one pick per moment** number (about 80%; a guess gets 9%).
4. **Real buys** at the bottom: "Real buys that match each rule, with links. Code picks them, so the model
   can't make them up." **Scroll fast**: some coin names are rude.

## If they ask

- **Why so slow?** About 20 rounds and 17 tests of the checklist. Once per wallet, about a dollar.
- **Why different numbers from the slides?** One wallet, one run; the slides average twelve wallets.
- **These buys lost money?** tried is about break-even. The playbook explains what he picks, not profit.
- **Any wallet?** Yes, but collecting a new wallet's data takes hours, so we use the shipped one.
- **What stops it cheating?** It only sees training weeks, through eight tools; a separate program scores it on hidden weeks.
