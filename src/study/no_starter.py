"""The agent without its starting point: the same agent, instructions and data, but no suggest_checklist
tool (study.agent --no-starter), so it never sees the rule learner's first checklist. One run per wallet,
set beside the full agent (the mean of its two runs), the rule learner and the single prompt, scored by
the same code as study.compare.

    python -m study.agent --wallet <name> --no-starter     # for each wallet, about $1.20
    python -m study.no_starter [--later <folder>]          # free

Writes results/no_starter.md and .json. The other systems' scores are read from results/compare.json.
"""
import argparse, glob, json, os

import numpy as np

from . import compare, evaluate

RESULTS = evaluate.RESULTS
PAIRS = [("nostarter", "agent"), ("nostarter", "learner"), ("nostarter", "single")]
WHO = [("single", "single prompt"), ("learner", "rule learner"), ("nostarter", "agent, no starting checklist"), ("agent", "agent")]
GROUPS = [("bots and copy traders", ("bot", "copytrader")), ("humans", ("human",)), ("all", compare.KINDS)]


def runs_of(wallet):
    """The wallet's finished runs without the starting checklist: [(playbook, run)], oldest first."""
    out = []
    for folder in sorted(glob.glob(os.path.join(RESULTS, wallet, "no-starter-*"))):
        playbook = evaluate.load_json(os.path.join(folder, "playbook.json"))
        if playbook:
            out.append((playbook, evaluate.load_json(os.path.join(folder, "run.json")) or {}, folder))
    return out


def calls_of(folder, name):
    n = 0
    with open(os.path.join(folder, "transcript.jsonl"), encoding="utf-8") as f:
        for line in f:
            n += sum(b.get("name") == name for b in json.loads(line).get("content") or [] if b.get("type") == "tool_use")
    return n


def gap_between_full_runs(wallet, score):
    """How far apart the full agent's two runs are on the held-out weeks (points of F1), or None."""
    got = [evaluate.headline(p)[score] for m, h, _, p, _ in evaluate.runs_of(wallet) if m == "agent" and not h]
    return abs(got[0] - got[1]) if len(got) == 2 and None not in got else None


def markdown(rows, later):
    parts = [("holdout", "Held-out weeks")] + ([("later", "Weeks after the study")] if later else [])
    ways = [("pick", "one pick per moment"), ("alone", "each coin alone")]
    runs = [r["run"] for r in rows]
    lines = ["# The agent without the rule learner's starting checklist", "",
             "The same agent without its `suggest_checklist` tool, so it never sees the rule learner's checklist. One run",
             "per wallet; the full agent is the mean of two. F1 in points, scored by the same code as `compare.md`.", "",
             f"{len(runs)} runs: ${sum(r['cost_usd'] for r in runs):.2f} in all, ${np.mean([r['cost_usd'] for r in runs]):.2f}, "
             f"{np.mean([r['turns'] for r in runs]):.0f} turns, {np.mean([r['tests'] for r in runs]):.0f} tests and "
             f"{np.mean([r['seconds'] for r in runs]) / 60:.1f} minutes each.", ""]
    for part, title in parts:
        for way, name in ways:
            use = compare.counted(rows, part)
            lines += [f"## {title}: {name}", "", "| wallet | kind | " + " | ".join(n for _, n in WHO) +
                      (" | the full agent's two runs differ by |" if part == "holdout" else " |"),
                      "|---|---|" + "---|" * (len(WHO) + (part == "holdout"))]
            for r in use:
                g = r["run_gap"][way]
                lines.append(f"| {r['wallet']} | {r['kind']} | " + " | ".join(f"{r[k][part][way]['f1'] * 100:.1f}" for k, _ in WHO) +
                             ((f" | {g * 100:.1f} |" if g is not None else " | |") if part == "holdout" else " |"))
            for label, kinds in GROUPS:
                g = [r for r in use if r["kind"] in kinds]
                lines.append(f"| *mean, {label}* | ({len(g)}) | " +
                             " | ".join(f"{np.mean([r[k][part][way]['f1'] for r in g]) * 100:.1f}" for k, _ in WHO) +
                             (" | |" if part == "holdout" else " |"))
            lines.append("")
            for a, b in PAIRS:
                t = compare.against(rows, part, way, a, b)
                lines.append(f"- No starting checklist against the {dict(WHO)[b]}: higher on {t['higher']} of {t['wallets']} wallets, "
                             f"mean gap {t['mean_gap'] * 100:+.1f} points (sign test p = {t['sign_test_p']:.2f}).")
            lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--later", help="the folder a later collection wrote to (its TRADER_DATA_DIR)")
    a = ap.parse_args()
    rows = []
    for old in compare.stored():
        runs = runs_of(old["wallet"])
        if not runs:
            print(f"{old['wallet']}: no run yet")
            continue
        print(old["wallet"], flush=True)
        frame, parts = compare.table(old["wallet"], a.later)
        y = frame["label"].to_numpy().astype(bool)
        row = {k: old[k] for k in ("wallet", "kind", "buys", "single", "learner", "agent")}
        row["nostarter"] = compare.mean_scores([compare.playbook_scores(frame, parts, y, p) for p, _, _ in runs])
        row["run"] = {k: float(np.mean([r.get(k) or 0 for _, r, _ in runs])) for k in ("cost_usd", "turns", "seconds")}
        row["run"]["tests"] = float(np.mean([calls_of(f, "evaluate") for _, _, f in runs]))
        row["run"]["suggest_calls"] = sum(calls_of(f, "suggest_checklist") for _, _, f in runs)
        row["run_gap"] = {"pick": gap_between_full_runs(old["wallet"], "pick_f1"), "alone": gap_between_full_runs(old["wallet"], "f1")}
        rows.append(row)
    with open(os.path.join(RESULTS, "no_starter.json"), "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    text = markdown(rows, a.later)
    with open(os.path.join(RESULTS, "no_starter.md"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
