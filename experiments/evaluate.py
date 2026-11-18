"""Rebuild every result of the report from the runs in results/ (no model calls, no network):

1. results/evaluation.md, .csv: per wallet, XGBoost, the agent (mean of its runs), the single prompt and
   the two ablations on held-out time, and the means by kind of wallet (study.evaluate);
2. results/uncertainty.md, .json: 95% ranges from resampling held-out days, each agent run, and the
   sign and Wilcoxon tests of agent against single prompt across wallets (study.uncertainty; slow on big
   wallets because every playbook is scored again, about 45 minutes for all twelve);
3. results/run_audit.md, .json: how the agent worked, read from its runs (study.run_audit);
4. results/figures/: the report's figures (study.figures);
5. results/report_tables/: the report's LaTeX tables and number macros (study.report_tables), including
   the comparison of every system when results/compare.json is there (python -m study.compare --later
   <folder>, which needs the collected data; see docs/experiments.md).

    python experiments/evaluate.py [--skip-uncertainty]
"""
import argparse, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from project_paths import child_env  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skip-uncertainty", action="store_true", help="reuse results/uncertainty.json")
    a = ap.parse_args()
    steps = ["study.evaluate"] + ([] if a.skip_uncertainty else ["study.uncertainty"]) + ["study.run_audit", "study.figures", "study.report_tables"]
    for module in steps:
        print(f"== {module}", flush=True)
        if subprocess.run([sys.executable, "-u", "-m", module], cwd=ROOT, env=child_env()).returncode:
            raise SystemExit(f"{module} failed")


if __name__ == "__main__":
    main()
