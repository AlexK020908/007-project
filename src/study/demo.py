"""The demo of the proposal: a wallet address in, a playbook out.

    python -m study.demo --address <wallet> [--name <short name>] [--kind human|bot|copytrader]
                         [--start YYYY-MM-DD --end YYYY-MM-DD] [--budget-usd 5] [--skip-collect]

Adds the wallet to experiments/config.toml when it is not there yet, collects its data (its trades and the
coins it skipped from Dune, the launch details from the web; the shared launch list is reused),
runs the XGBoost baseline and then the agent, and prints where the playbook is with its held-out
precision, recall and the share of its buys it leaves unexplained. A wallet already collected goes
straight to the study with --skip-collect.
"""
import argparse, glob, json, os, re, subprocess, sys, tomllib

from project_paths import CONFIG, DATA_DIR, ENV_FILE, RESULTS_DIR, ROOT
from project_paths import child_env
ADDRESS = re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$")


def run(args):
    print("$ " + " ".join(args), flush=True)
    return subprocess.run([sys.executable, "-u", *args], cwd=ROOT, env=child_env()).returncode


def ensure_wallet(address, name, kind, start, end):
    path = CONFIG
    with open(path, "rb") as f:
        cfg = tomllib.load(f)
    for w in cfg["wallets"]:
        if w["address"] == address:
            return w["name"]
    name = name or address[:6].lower()
    if any(w["name"] == name for w in cfg["wallets"]):
        raise SystemExit(f"a wallet named {name} is already in experiments/config.toml; pass --name")
    block = f'\n[[wallets]]\nname = "{name}"\nkind = "{kind}"\naddress = "{address}"\n'
    if start:
        block += f'start = "{start}"\n'
    if end:
        block += f'end = "{end}"\n'
    with open(path, "a", encoding="utf-8", newline="") as f:
        f.write(block)
    print(f"added {name} ({kind}) to experiments/config.toml")
    return name


def latest_playbook(name, mode="agent"):
    folders = sorted(glob.glob(os.path.join(RESULTS_DIR, name, f"{mode}-[0-9]*")))
    for folder in reversed(folders):
        path = os.path.join(folder, "playbook.json")
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                return folder, json.load(f)
    return None, None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--address", required=True)
    ap.add_argument("--name", help="a short name for the files; default: the first six characters of the address")
    ap.add_argument("--kind", default="unknown", choices=["human", "bot", "copytrader", "unknown"])
    ap.add_argument("--start", help="the wallet's own window inside [window] of experiments/config.toml")
    ap.add_argument("--end")
    ap.add_argument("--budget-usd", type=float, default=5.0)
    ap.add_argument("--skip-collect", action="store_true", help="the data is already in data/final")
    ap.add_argument("--mode", default="agent", choices=["agent", "fake"],
                    help="fake: a scripted stand-in for Claude, to rehearse the demo without spending anything")
    a = ap.parse_args()
    if not ADDRESS.match(a.address):
        raise SystemExit(f"{a.address} is not a Solana address")
    name = ensure_wallet(a.address, a.name, a.kind, a.start, a.end)
    if not a.skip_collect and run(["-m", "collect.run", "--wallet", name]):
        raise SystemExit("the collection failed; see above")
    if not os.path.exists(os.path.join(DATA_DIR, "final", f"{name}.csv")):
        raise SystemExit(f"no data/final/{name}.csv: nothing to study")
    if run(["-m", "study.baseline", "--wallet", name]):
        raise SystemExit("the baseline failed")
    if run(["-m", "study.agent", "--wallet", name, "--budget-usd", str(a.budget_usd), "--mode", a.mode]):
        raise SystemExit("the agent failed")
    folder, playbook = latest_playbook(name, a.mode)
    if not playbook:
        raise SystemExit("the agent left no playbook")
    held, one = playbook["scores"]["holdout"]["playbook"], playbook["scores"]["holdout"].get("one_pick")
    print(f"\n{name}: {len(playbook['rules'])} signs; on held-out time, each coin judged alone: precision {held['precision'] * 100:.0f}%, "
          f"recall {held['recall'] * 100:.0f}%, {held['unexplained_buys'] * 100:.0f}% of its buys unexplained"
          + (f"; one pick per moment: precision {one['precision'] * 100:.0f}%, recall {one['recall'] * 100:.0f}%" if one else ""))
    print(f"the playbook: {os.path.join(folder, 'playbook.md')}")


if __name__ == "__main__":
    main()
