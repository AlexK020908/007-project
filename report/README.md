# Final report (COMS E6998-007, due Dec 15)

IEEE conference format (`IEEEtran`), as the course recommends.

## Compile it
1. On overleaf.com: New Project → Upload Project → upload a zip of this folder.
2. Compile `main.tex` (pdfLaTeX; Overleaf runs BibTeX by itself).

## Before submitting
- The TA-feedback section says no feedback had arrived when it was written; if it arrives before
  submitting, update that section and `docs/ta_feedback.md`.
- The tables (`tables/`) and figures (`figures/`) are generated from the study's results; don't edit them by hand.
  To regenerate them, from the repository's root: `python experiments/evaluate.py`, then copy
  `results/report_tables/*.tex` into `tables/` and `results/figures/*.pdf` into `figures/`.
