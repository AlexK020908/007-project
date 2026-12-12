"""Where the project keeps its settings, keys, data and results. Every module takes its paths from here.

- ROOT: the repository.
- CONFIG: experiments/config.toml, the wallets, the window and every sampling setting (TRADER_CONFIG to
  use another, e.g. experiments/config_after_window.toml; give it its own TRADER_DATA_DIR).
- ENV_FILE: .env, the API keys (see .env.example).
- RESULTS_DIR: results/ by default (TRADER_RESULTS_DIR to change it).
- DATA_DIR: data/ by default. The collected data is several GB and is not in the repository; set
  TRADER_DATA_DIR (in the environment or in .env) to keep it elsewhere.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(ROOT, ".env")


def env_value(name):
    """A setting from the environment, else from .env, else None."""
    if os.environ.get(name):
        return os.environ[name]
    try:
        with open(ENV_FILE, encoding="utf-8") as f:
            for line in f:
                if line.startswith(name + "="):
                    return line.split("=", 1)[1].strip().strip('"') or None
    except OSError:
        pass
    return None


CONFIG = os.path.join(ROOT, env_value("TRADER_CONFIG") or os.path.join("experiments", "config.toml"))
DATA_DIR = env_value("TRADER_DATA_DIR") or os.path.join(ROOT, "data")
# Results go to results/ unless TRADER_RESULTS_DIR says otherwise (the demo's integration test uses a temporary one).
RESULTS_DIR = env_value("TRADER_RESULTS_DIR") or os.path.join(ROOT, "results")


def child_env():
    """The environment for the Python processes the project starts (the tool server, the collector's and
    the study's steps): the current one, with src/ on the path so they import the same code."""
    src = os.path.join(ROOT, "src")
    path = os.environ.get("PYTHONPATH", "")
    return {**os.environ, "PYTHONPATH": src + (os.pathsep + path if path else "")}
