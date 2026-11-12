"""The demo: a wallet address in, a playbook out.

    python demo/app.py --sample            # the wallet shipped in data/sample (needs ANTHROPIC_API_KEY)
    python demo/app.py --sample --fake     # the same with a scripted stand-in for Claude: no key, no cost
    python demo/app.py --address <wallet> [--kind human|bot|copytrader]   # collect a new wallet first
                                           # (DUNE_API_KEY and CODEX_API_KEY; takes hours for a busy wallet)

Steps: the wallet's data (the sample, data already collected, or a fresh collection), the XGBoost
baseline, the agent (Claude Opus 5.5 with the study's seven tools), then the playbook: each rule in plain
words with its precision and recall on held-out weeks the agent never saw, and the share of the
wallet's buys no rule explains. Last, the buys behind the rules: real held-out buys each rule caught,
with the wallet it followed or the known traders already in when the rule looks at that, and buys no
rule caught, each with a Solscan link (src/study/examples.py; also written to examples.md in the run's
folder). It uses the same code as the experiments (src/study/demo.py).
"""
import argparse, json, os, shutil, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from project_paths import DATA_DIR, env_value  # noqa: E402
from study import demo, examples  # noqa: E402

SAMPLES = os.path.join(ROOT, "demo", "sample_inputs.json")
SAMPLE_DATA = os.path.join(ROOT, "data", "sample")


def step(title):
    print(f"\n== {title}", flush=True)
    return time.time()


def done(t0):
    print(f"   ({time.time() - t0:.0f} s)", flush=True)


def install_sample(name):
    """Put the shipped sample wallet's files where the study reads them, unless they are there already."""
    final = os.path.join(DATA_DIR, "final")
    os.makedirs(final, exist_ok=True)
    copied = 0
    for fn in os.listdir(SAMPLE_DATA):
        if fn.startswith(name) and not os.path.exists(os.path.join(final, fn)):
            shutil.copy(os.path.join(SAMPLE_DATA, fn), os.path.join(final, fn))
            copied += 1
    print(f"   sample data for {name}: {'copied to ' + final if copied else 'already in ' + final}")


def show(folder, playbook):
    held = playbook["scores"]["holdout"]
    p = held["playbook"]
    run = json.load(open(os.path.join(folder, "run.json"), encoding="utf-8")) if os.path.exists(os.path.join(folder, "run.json")) else {}
    summary = run.get("summary", "")
    if "## In one sentence" in summary:
        print("\n" + summary.split("## In one sentence", 1)[1].strip().split("\n")[0])
    print(f"\nThe playbook, scored on {held['buys']} buys in held-out time the agent never saw:")
    width = max(len(r["name"]) for r in playbook["rules"]) if playbook["rules"] else 4
    print(f"  {'rule'.ljust(width)}  precision  recall  what it says")
    for r in playbook["rules"]:
        s = held["rules"].get(r["name"], {})
        pr = f"{s['precision'] * 100:.0f}%" if s.get("precision") is not None else "--"
        rc = f"{s['recall'] * 100:.0f}%" if s.get("recall") is not None else "--"
        print(f"  {r['name'].ljust(width)}  {pr:>9}  {rc:>6}  {r.get('description', '')[:90]}")
    print(f"  {'any rule'.ljust(width)}  {p['precision'] * 100:>8.0f}%  {p['recall'] * 100:>5.0f}%  "
          f"({p['unexplained_buys'] * 100:.0f}% of its buys unexplained; chance precision is about 9%)")
    print(f"\nFull playbook: {os.path.join(folder, 'playbook.md')}")
    if run.get("cost_usd") is not None:
        print(f"Agent: {run.get('turns')} turns, ${run['cost_usd']:.2f}, {run.get('seconds', 0):.0f} s")


def show_examples(name, folder, playbook):
    """Real held-out buys each rule caught. The scored playbook above is the result; these are extra, so a
    failure here prints why instead of ending the demo."""
    try:
        found = examples.for_run(name, folder, playbook)
        print("\n".join(examples.text_lines(found)))
        print(f"\nThe same buys, every coin, block and wallet linked: {examples.write(folder, name, found)}")
    except Exception as e:  # noqa: BLE001
        print(f"\n(the buys behind the rules could not be listed: {type(e).__name__}: {e})")


def main():
    try:
        sys.stdout.reconfigure(errors="replace")  # a coin name the console can't show prints as ?, never a crash
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    who = ap.add_mutually_exclusive_group(required=True)
    who.add_argument("--sample", action="store_true", help="the wallet shipped in data/sample")
    who.add_argument("--address", help="any Solana wallet address")
    ap.add_argument("--kind", default="unknown", choices=["human", "bot", "copytrader", "unknown"])
    ap.add_argument("--name", help="a short name for its files")
    ap.add_argument("--fake", action="store_true", help="a scripted stand-in for Claude: no key, no cost")
    ap.add_argument("--budget-usd", type=float, default=2.0, help="the agent's spending cap (a run costs about $0.60)")
    a = ap.parse_args()

    samples = json.load(open(SAMPLES, encoding="utf-8"))["wallets"]
    if a.sample:
        w = next(s for s in samples if s["data_included"])
        address, name, kind, collect = w["address"], w["name"], w["kind"], False
    else:
        address, name, kind, collect = a.address, a.name, a.kind, True
    if not demo.ADDRESS.match(address):
        raise SystemExit(f"{address} is not a Solana address (32-44 letters and digits, no 0, O, I or l)")
    if not a.fake and not env_value("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY is not set: put it in .env (see .env.example), or add --fake to run "
                         "the demo with a scripted stand-in for Claude")
    if collect and not env_value("DUNE_API_KEY"):
        raise SystemExit("collecting a new wallet needs DUNE_API_KEY (and CODEX_API_KEY) in .env; "
                         "or run `python demo/app.py --sample`")

    start = time.time()
    t = step(f"1. The wallet: {address} ({kind})")
    name = demo.ensure_wallet(address, name, kind, None, None)
    if a.sample:
        install_sample(name)
    elif not os.path.exists(os.path.join(DATA_DIR, "final", f"{name}.csv")):
        print("   collecting its trades and the coins it skipped (Dune), then the coins' details (web)")
        if demo.run(["-m", "collect.run", "--wallet", name]):
            raise SystemExit("the collection failed; the messages above say where (see docs/tutorial.md, Troubleshooting)")
    else:
        print(f"   already collected: {os.path.join(DATA_DIR, 'final', name + '.csv')}")
    done(t)

    t = step("2. XGBoost baseline (the accuracy ceiling, and the leakage test)")
    if demo.run(["-m", "study.baseline", "--wallet", name]):
        raise SystemExit("the baseline failed; see above")
    done(t)

    t = step(f"3. The agent ({'scripted stand-in, no API calls' if a.fake else 'Claude Opus 5.5 with seven tools'})")
    mode = "fake" if a.fake else "agent"
    if demo.run(["-m", "study.agent", "--wallet", name, "--budget-usd", str(a.budget_usd), "--mode", mode]):
        raise SystemExit("the agent failed; see above")
    done(t)

    folder, playbook = demo.latest_playbook(name, mode)
    if not playbook:
        raise SystemExit("the agent left no playbook")
    show(folder, playbook)
    show_examples(name, folder, playbook)
    print(f"\nTotal: {time.time() - start:.0f} s")


if __name__ == "__main__":
    main()
