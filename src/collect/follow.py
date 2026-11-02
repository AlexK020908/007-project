"""Run the web steps (launch details, Codex, build) for each wallet right behind its Dune steps, which
another collector runs at the same time:

    python -m collect.run --wallet a --wallet b --steps trades,rows,leaders     # Dune, one wallet after another
    python -m collect.follow --wallet a --wallet b                              # the web steps, close behind

A wallet's Dune steps are done when its leaders file for its own window is on disk: that query comes
last. This one waits for that file, then runs `collect.run --wallet <name> --steps details,codex,build`.
The two never touch the same files at the same moment, and the details cache merges what each run saved.
"""
import argparse, os, subprocess, sys, time, tomllib
from datetime import datetime, timezone

from project_paths import CONFIG, DATA_DIR, ENV_FILE, ROOT, child_env
DATA = DATA_DIR


def windows():
    """name -> (start, end) as collect.run works them out, for the full window in experiments/config.toml."""
    with open(CONFIG, "rb") as f:
        cfg = tomllib.load(f)
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=None)
    start = datetime.fromisoformat(cfg["window"]["start"])
    end = min(datetime.fromisoformat(cfg["window"]["end"]), today)
    out = {}
    for w in cfg["wallets"]:
        w_start = datetime.fromisoformat(w["start"]) if w.get("start") else start
        w_end = min(datetime.fromisoformat(w["end"]), end) if w.get("end") else end
        out[w["name"]] = (f"{w_start:%Y-%m-%d}", f"{w_end:%Y-%m-%d}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wallet", action="append", required=True, help="in the order the Dune collector takes them")
    ap.add_argument("--every", type=int, default=60, help="seconds between looks for the next leaders file")
    ap.add_argument("--hours", type=float, default=48.0, help="give up waiting after this long")
    a = ap.parse_args()
    win = windows()
    deadline = time.time() + a.hours * 3600
    for name in a.wallet:
        if name not in win:
            raise SystemExit(f"no wallet named {name} in experiments/config.toml")
        leaders = os.path.join(DATA, "dune", name, f"leaders_{win[name][0]}_{win[name][1]}.csv")
        while not os.path.exists(leaders):
            if time.time() > deadline:
                raise SystemExit(f"{name}: no leaders file after {a.hours:g} h; stopping")
            time.sleep(a.every)
        print(f"==== {name}: Dune steps done; launch details, Codex, build ====", flush=True)
        code = subprocess.run([sys.executable, "-u", "-m", "collect.run", "--wallet", name, "--steps", "details,codex,build"],
                              cwd=ROOT, env=child_env()).returncode
        print(f"==== {name}: web steps exit {code} ====", flush=True)
    print("==== follow: every wallet done ====", flush=True)


if __name__ == "__main__":
    main()
