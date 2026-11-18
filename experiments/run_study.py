"""Run every condition of the study for every wallet in experiments/config.toml whose data is collected:
the XGBoost baselines (all columns, without off-chain, without copy-trading), the agent twice, the single
prompt, and the agent without each column group. Finished conditions are skipped, so it can be rerun.

    python experiments/run_study.py [--only decu,truno] [--repeats 2] [--watch]

Needs ANTHROPIC_API_KEY in .env, and the launch index (Qdrant) running for the agent's similar_launches
tool (docs/tutorial.md); agent runs wait while either is missing. About $1.20 and 6 minutes per agent run.
Same as `python -m study.run_all`.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))

from study import run_all  # noqa: E402

if __name__ == "__main__":
    if "--repeats" not in sys.argv:
        sys.argv += ["--repeats", "2"]
    run_all.main()
