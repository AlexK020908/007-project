"""The demo: a wallet address in, a playbook out.

    python demo/app.py --sample            # the wallet shipped in data/sample (needs ANTHROPIC_API_KEY)
    python demo/app.py --sample --fake     # the same with a scripted stand-in for Claude: no key, no cost
    python demo/app.py --address <wallet> [--kind human|bot|copytrader]   # collect a new wallet first
                                           # (DUNE_API_KEY and CODEX_API_KEY; takes hours for a busy wallet)

Steps: the wallet's data (the sample, data already collected, or a fresh collection), the XGBoost
baseline, the agent (Claude Opus 5.5 with the study's eight tools), then the playbook: each sign in plain
words with its points and its precision and recall on held-out weeks the agent never saw, the playbook's
two scores (each coin judged alone; one pick per moment), and the share of the wallet's buys it leaves
unexplained. Last, the buys behind the signs: real held-out buys showing each sign, with the wallet it
followed or the known traders already in when the sign looks at that, and buys the playbook says no to,
each with a Solscan link (src/study/examples.py; also written to examples.md in the run's
folder). It uses the same code as the experiments (src/study/demo.py). At the end it writes demo.md and demo.html
in the run's folder, and prints a link to each: the whole run on one page (the leakage test, every turn with what the agent said, the
playbook, and the buys behind each sign).
"""
import argparse, json, os, shutil, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
# The sample wallet is also one of the study's wallets. Its demo runs go to results/demo/, so that they
# never mix with the study's own runs of it (the evaluation reads every run under results/<wallet>/).
if "--sample" in sys.argv and not os.environ.get("TRADER_RESULTS_DIR"):
    os.environ["TRADER_RESULTS_DIR"] = os.path.join(ROOT, "results", "demo")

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
    th, one = playbook.get("thresholds") or {}, held.get("one_pick")
    whole = f"a score of {th['buy_at']:g} or more" if th else "any rule"
    width = max([len(r["name"]) for r in playbook["rules"]] + [len(whole), 20])
    share = lambda x: f"{x * 100:.0f}%" if x is not None else "--"
    print(f"  {'sign'.ljust(width)}  points  precision  recall  what it says")
    for r in playbook["rules"]:
        s = held["rules"].get(r["name"], {})
        print(f"  {r['name'].ljust(width)}  {r.get('points', 1):>6}  {share(s.get('precision')):>9}  {share(s.get('recall')):>6}  "
              f"{r.get('description', '')[:90]}")
    print(f"  {whole.ljust(width)}  {'':>6}  {share(p['precision']):>9}  {share(p['recall']):>6}  "
          f"each coin judged alone ({share(p['unexplained_buys'])} of its buys unexplained; chance precision is about 9%)")
    if one:
        tie = f", ties to the higher {th['tie']}" if th.get("tie") else ""
        print(f"  {'one pick per moment'.ljust(width)}  {'':>6}  {share(one['precision']):>9}  {share(one['recall']):>6}  "
              f"the top-scoring coin of each moment, if it scores {th['pick_at']:g} or more{tie}")
    print(f"\nFull playbook: {os.path.join(folder, 'playbook.md')}")
    if run.get("cost_usd") is not None:
        print(f"Agent: {run.get('turns')} turns, ${run['cost_usd']:.2f}, {run.get('seconds', 0):.0f} s")


def show_examples(name, folder, playbook):
    """Real held-out buys showing each sign. The scored playbook above is the result; these are extra, so a
    failure here prints why instead of ending the demo."""
    try:
        found = examples.for_run(name, folder, playbook)
        print("\n".join(examples.text_lines(found)))
        print(f"\nThe same buys, every coin, block and wallet linked: {examples.write(folder, name, found)}")
    except Exception as e:  # noqa: BLE001
        print(f"\n(the buys behind the signs could not be listed: {type(e).__name__}: {e})")


TOOLS = {
    "compare": "compares bought and skipped coins on some columns",
    "leaders": "checks whether the wallet buys right behind particular wallets",
    "sample_examples": "looks at example rows",
    "similar_launches": "searches the name index for look-alike launches",
    "add_feature": "writes a new column in Python",
    "train_xgb": "asks which columns XGBoost relies on",
    "suggest_checklist": "gets the rule learner's first checklist",
    "evaluate": "tests a checklist on the validation weeks",
}


def first_sentence(text):
    text = " ".join(text.split())
    for end in (". ", "? ", "! "):
        if end in text:
            text = text.split(end, 1)[0] + end.strip()
            break
    return text[:160].replace("|", "/")


def write_report(name, folder, playbook, seconds):
    """demo.md in the run's folder: the whole demo in one page, in the order it ran."""
    pct = lambda x: f"{x * 100:.0f}%" if x is not None else "--"
    run = json.load(open(os.path.join(folder, "run.json"), encoding="utf-8")) if os.path.exists(os.path.join(folder, "run.json")) else {}
    base_path = os.path.join(os.path.dirname(folder), "baseline.json")
    base = json.load(open(base_path, encoding="utf-8")) if os.path.exists(base_path) else {}
    held, th = playbook["scores"]["holdout"], playbook.get("thresholds") or {}
    out = [f"# Demo: wallet {name}", "",
           f"{run.get('turns', '?')} turns, ${run.get('cost_usd', 0):.2f}, {seconds:.0f} s in all.", ""]

    shuffled, real = base.get("shuffled_label_test") or {}, base.get("holdout_scores") or {}
    if shuffled:
        out += ["## 1. The leakage test", "",
                f"XGBoost trained on the real answers picks the bought coin {pct(real.get('picks_bought_coin'))} of the time. "
                f"Trained on **scrambled** answers it picks it {pct(shuffled.get('picks_bought_coin'))} of the time, about "
                "chance (9%), so the columns don't give the answer away.", ""]

    out += ["## 2. What the agent did, turn by turn", "",
            "| Turn | Tools | What it said | Cost so far |", "|---|---|---|---|"]
    try:
        with open(os.path.join(folder, "transcript.jsonl"), encoding="utf-8") as f:
            for line in f:
                t = json.loads(line)
                if t.get("role") != "assistant":
                    continue
                blocks = t.get("content") or []
                tools = [b["name"] for b in blocks if b.get("type") == "tool_use"]
                said = " ".join(b.get("text", "") for b in blocks if b.get("type") == "text")
                note = ("submits its playbook and writes the summary below" if "## In one sentence" in said
                        else first_sentence(said) if said.strip() else "")
                out.append(f"| {t['turn']} | {', '.join(tools) or 'done'} | {note} | "
                           f"${t.get('cost_so_far', 0):.2f} |")
    except OSError:
        out.append("| | (no transcript) | | |")
    out += ["", "The tools: " + "; ".join(f"`{k}` {v}" for k, v in TOOLS.items()) + ".", ""]

    summary = run.get("summary", "")
    if "## In one sentence" in summary:
        out += ["## 3. The strategy, in the agent's words", "",
                "> " + summary.split("## In one sentence", 1)[1].strip().split("\n")[0], ""]

    p, one = held["playbook"], held.get("one_pick")
    out += [f"## 4. The playbook, scored on {held['buys']} buys in weeks the agent never saw", "",
            "| Sign | Points | Precision | Recall | What it says |", "|---|---|---|---|---|"]
    for r in playbook["rules"]:
        sc = held["rules"].get(r["name"], {})
        out.append(f"| {r['name']} | {r.get('points', 1)} | {pct(sc.get('precision'))} | {pct(sc.get('recall'))} | "
                   f"{r.get('description', '').replace('|', '/')} |")
    whole = f"a score of {th['buy_at']:g} or more" if th else "any rule"
    out.append(f"| **{whole}** | | **{pct(p['precision'])}** | **{pct(p['recall'])}** | each coin judged alone |")
    if one:
        out.append(f"| **one pick per moment** | | **{pct(one['precision'])}** | **{pct(one['recall'])}** | "
                   "the top-scoring coin of each moment: **the headline number** (a guess gets 9%) |")
    out += ["", "Precision: when the sign shows, how often the wallet bought. Recall: how many of its buys show the sign.", ""]

    ex = os.path.join(folder, "examples.md")
    if os.path.exists(ex):
        body = open(ex, encoding="utf-8").read().split("\n", 1)[1]
        out += ["## 5. Real buys behind each sign", "", body.replace("\n## ", "\n### ").strip(), ""]
    path = os.path.join(folder, "demo.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    return path



PAGE = """<!doctype html><html><head><meta charset="utf-8"><title>Demo: {name}</title>
<style>
body{{font:17px/1.5 -apple-system,"Segoe UI",Arial,sans-serif;max-width:1100px;margin:32px auto;padding:0 20px;color:#14213d;background:#f6f4ee}}
h1{{font-size:32px}} h2{{margin-top:36px;border-bottom:2px solid #d9692a;padding-bottom:4px}} h3{{margin-top:24px}}
table{{border-collapse:collapse;width:100%;margin:12px 0;background:#fff}}
th,td{{border:1px solid #ddd8cc;padding:6px 10px;text-align:left;vertical-align:top}} th{{background:#e9e4d8}}
blockquote{{margin:12px 0;padding:12px 18px;background:#14213d;color:#f6f4ee;border-radius:8px}}
code{{background:#e9e4d8;padding:1px 5px;border-radius:4px}} a{{color:#2c6aa8}}
</style></head><body>
{body}
</body></html>"""


def write_page(md_path, name):
    """demo.html beside demo.md: the same report as a formatted page, or None when no converter is installed
    (mistune comes with jupyter, in requirements.txt)."""
    try:
        import mistune
    except ImportError:
        return None
    body = mistune.html(open(md_path, encoding="utf-8").read()).replace("<a href=", '<a target="_blank" href=')
    path = os.path.splitext(md_path)[0] + ".html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(PAGE.format(name=name, body=body))
    return path


def link(path):
    """A link the terminal can open with Ctrl+click: a file:// address (spaces encoded), wrapped in the
    escape code that Windows Terminal and VS Code's terminal show as a link."""
    import pathlib
    uri = pathlib.Path(path).resolve().as_uri()
    return f"\033]8;;{uri}\033\\{uri}\033]8;;\033\\"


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
    ap.add_argument("--budget-usd", type=float, default=3.0, help="the agent's spending cap (a run on the sample wallet costs about $1)")
    ap.add_argument("--max-turns", type=int, default=40,
                    help="the agent's turn limit; a full run on the sample wallet takes about 5 minutes, "
                         "and --max-turns 10 about 3.5")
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

    t = step(f"3. The agent ({'scripted stand-in, no API calls' if a.fake else 'Claude Opus 5.5 with eight tools'})")
    mode = "fake" if a.fake else "agent"
    if demo.run(["-m", "study.agent", "--wallet", name, "--budget-usd", str(a.budget_usd), "--max-turns", str(a.max_turns),
                 "--mode", mode]):
        raise SystemExit("the agent failed; see above")
    done(t)

    folder, playbook = demo.latest_playbook(name, mode)
    if not playbook:
        raise SystemExit("the agent left no playbook")
    show(folder, playbook)
    show_examples(name, folder, playbook)
    total = time.time() - start
    try:
        md = write_report(name, folder, playbook, total)
        page = write_page(md, name)
        print("\nThe whole run as one page. Ctrl+click to open:")
        if page:
            print(f"  in your browser: {link(page)}")
        print(f"  as Markdown:     {link(md)}")
    except Exception as e:  # noqa: BLE001
        print(f"\n(the one-page report could not be written: {type(e).__name__}: {e})")
    print(f"\nTotal: {total:.0f} s")


if __name__ == "__main__":
    main()
