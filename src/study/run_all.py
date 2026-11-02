"""Run the study for every wallet whose data has landed and whose results are missing or older
than its data: the XGBoost baseline (and the two baselines with a column group hidden), the
agent, the single prompt, the agent without the off-chain columns and without the copy-trading
columns; then the evaluation table. With --watch it keeps looking every few minutes, so it can
run beside the collector and pick each wallet up as its file appears, until every wallet in
experiments/config.toml is done or --hours have passed. A condition that fails is logged and not retried
in the same run.

    python -m study.run_all [--watch] [--hours 18] [--budget-usd 5] [--only name,name]
"""
import argparse, datetime as dt, glob, os, re, subprocess, sys, time, tomllib

from collect import qdrant_index

from project_paths import CONFIG, DATA_DIR, ENV_FILE, RESULTS_DIR, ROOT
from project_paths import child_env
FINAL = os.path.join(DATA_DIR, "final")
RESULTS = RESULTS_DIR
RUN_DIR = re.compile(r"^(?P<mode>agent|single-prompt)(?:-(?P<hide>[a-z-]+?))?-(?P<stamp>\d{8}-\d{6})$")
# (what to run, the result that shows it ran)
CONDITIONS = [
    ("baseline", ()), ("baseline", ("offchain",)), ("baseline", ("copytrading",)),
    ("agent", ()), ("single-prompt", ()), ("agent", ("offchain",)), ("agent", ("copytrading",)),
]
SETTLE_S = 90  # a data file younger than this may still be being written
NO_CREDIT = "credit balance is too low"  # what the Anthropic API says when the account is empty


def wallets():
    with open(CONFIG, "rb") as f:
        return [w["name"] for w in tomllib.load(f)["wallets"] if not w.get("exclude")]


def data_mtime(name):
    path = os.path.join(FINAL, f"{name}.csv")
    if not os.path.exists(path):
        return None
    m = os.path.getmtime(path)
    return m if time.time() - m > SETTLE_S else None


def agent_runs_since(name, since):
    """How many finished runs of the full agent (nothing hidden) the wallet has, written after `since`."""
    n = 0
    for folder in glob.glob(os.path.join(RESULTS, name, "*")):
        m = RUN_DIR.match(os.path.basename(folder))
        path = os.path.join(folder, "playbook.json")
        if m and m["mode"] == "agent" and not m["hide"] and os.path.exists(path) and os.path.getmtime(path) > since:
            n += 1
    return n


def result_mtime(name, kind, hide):
    """When the newest result of this condition was written, or None."""
    if kind == "baseline":
        path = os.path.join(RESULTS, name, "baseline" + ("-" + "-".join(hide) if hide else "") + ".json")
        return os.path.getmtime(path) if os.path.exists(path) else None
    newest = None
    for folder in glob.glob(os.path.join(RESULTS, name, "*")):
        m = RUN_DIR.match(os.path.basename(folder))
        if not m or m["mode"] != kind or tuple(h for h in (m["hide"] or "").split("-") if h) != hide:
            continue
        path = os.path.join(folder, "playbook.json")
        if os.path.exists(path):
            newest = max(newest or 0, os.path.getmtime(path))
    return newest


def command(name, kind, hide, budget):
    args = [sys.executable, "-u", "-m", f"study.{'agent' if kind != 'baseline' else 'baseline'}", "--wallet", name]
    if kind == "single-prompt":
        args += ["--mode", "single-prompt"]
    if hide:
        args += ["--hide", ",".join(hide)]
    if kind != "baseline":
        args += ["--budget-usd", str(budget)]
    return args


def log(text):
    line = f"{dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M}Z {text}"
    print(line, flush=True)
    with open(os.path.join(RESULTS, "run_all.log"), "a", encoding="utf-8") as f:
        f.write(line + "\n")


def pending(names, failed, repeats=1):
    """(name, kind, hide) still to run: data landed, result missing or older than the data; and the
    full agent again until it has `repeats` runs on the current data (the spread between runs)."""
    out = []
    for name in names:
        data = data_mtime(name)
        if data is None:
            continue
        for kind, hide in CONDITIONS:
            if (name, kind, hide) in failed:
                continue
            got = result_mtime(name, kind, hide)
            if got is None or got < data:
                out.append((name, kind, hide))
        if ("agent", ()) in CONDITIONS and (name, "agent", ()) not in failed:
            have = agent_runs_since(name, data) + sum(1 for t in out if t == (name, "agent", ()))
            out += [(name, "agent", ())] * max(0, repeats - have)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--watch", action="store_true", help="keep looking for wallets whose data lands later")
    ap.add_argument("--hours", type=float, default=18.0, help="with --watch: give up after this long")
    ap.add_argument("--every", type=int, default=300, help="with --watch: seconds between looks")
    ap.add_argument("--budget-usd", type=float, default=5.0)
    ap.add_argument("--only", default="", help="comma-separated wallet names; default: every wallet in experiments/config.toml")
    ap.add_argument("--repeats", type=int, default=2, help="runs of the full agent per wallet, for the spread between runs")
    a = ap.parse_args()
    os.makedirs(RESULTS, exist_ok=True)
    only = {n for n in a.only.split(",") if n}
    deadline = time.time() + a.hours * 3600
    failed = set()
    log("run_all: start" + (f", watching for {a.hours:g} h" if a.watch else ""))
    while True:
        names = [n for n in wallets() if not only or n in only]
        todo = pending(names, failed, a.repeats)
        no_credit = False
        # Without the launch index the agent loses its similar_launches tool, and its runs would not be
        # comparable with the others: agent runs wait for the next pass, as they do without credit.
        index_up = None
        for name, kind, hide in todo:
            label = f"{name}: {kind}" + (f" without {','.join(hide)}" if hide else "")
            if no_credit and kind != "baseline":
                continue  # Claude runs wait for the next pass
            if kind == "agent":
                if index_up is None:
                    index_up = qdrant_index.reachable()
                    if not index_up:
                        log("agent runs waiting: the launch index (Qdrant, in Docker) is not reachable; start Docker "
                            "and `docker start trader-qdrant`, and they run on the next pass")
                if not index_up:
                    continue
            log(label + " ...")
            proc = subprocess.run(command(name, kind, hide, a.budget_usd), cwd=ROOT, env=child_env(), capture_output=True,
                                  text=True, encoding="utf-8", errors="replace")
            sys.stdout.write(proc.stdout + proc.stderr)
            sys.stdout.flush()
            if proc.returncode and NO_CREDIT in proc.stdout + proc.stderr:
                # The Anthropic account is empty: not this run's fault. Claude runs are skipped for the
                # rest of the pass and tried again on the next, so topping up resumes the study.
                no_credit = True
                log(f"{label}: waiting, the Anthropic account is out of credit; Claude runs are tried again next pass")
            elif proc.returncode:
                failed.add((name, kind, hide))
                log(f"{label}: FAILED (exit {proc.returncode}); not retried this run")
            else:
                log(f"{label}: done")
        if todo:
            subprocess.run([sys.executable, "-m", "study.evaluate"], cwd=ROOT, env=child_env())
            log("evaluation table rebuilt")
        waiting = [n for n in names if data_mtime(n) is None]
        if not a.watch or (not waiting and not pending(names, failed, a.repeats)):
            break
        if time.time() > deadline:
            log(f"run_all: deadline reached; still without data: {', '.join(waiting) or 'none'}")
            break
        time.sleep(a.every)
    log(f"run_all: end; failed: {sorted(failed) or 'none'}")


if __name__ == "__main__":
    main()
