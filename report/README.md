# Final report (COMS E6998-007, due Dec 15)

IEEE conference format (`IEEEtran`), as the course recommends.

`report.pdf` is the compiled report, as submitted. Recompile and replace it after any change to `main.tex`.

## Compile it
1. On overleaf.com: New Project → Upload Project → upload a zip of this folder.
2. Compile `main.tex` (pdfLaTeX; Overleaf runs BibTeX by itself).

## Before submitting
- The TA-feedback section says no feedback had arrived when it was written; if it arrives before
  submitting, update that section and `docs/ta_feedback.md`.
- The tables (`tables/`) and figures (`figures/`) are generated from the study's results; don't edit them by hand.
  To regenerate them, from the repository's root: `python -m study.compare --later <folder>` (every system
  side by side; it needs the collected data, see `data/README.md`), then `python experiments/evaluate.py`,
  then copy `results/report_tables/*.tex` into `tables/` and `results/figures/*.pdf` into `figures/`.
- The generated files: the tables `wallets.tex`, `main.tex`, `compare.tex`, `compare_wallets.tex`,
  `ablations.tex`, `cost.tex`, `tools.tex` and `playbooks.tex` (the appendix); `numbers.tex` and
  `compare_macros.tex`, which hold numbers the text quotes, as macros; and the figures
  `agent_vs_single.pdf` and `ablations.pdf`.
- One number is set by hand near the top of `main.tex`: `\LaterCredits`, the Dune credits spent on the weeks
  after the study. Keep it equal to the table in `data/README.md`.
