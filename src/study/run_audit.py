"""How the agent worked, read from what its runs left behind (run.json, tool_calls.jsonl,
playbook.json): how much of its budget of turns and dollars it used, which tools it called and in what
order, how often it consulted XGBoost and tested a checklist, and how far its scores fall from the weeks
it wrote on to the held-out weeks.

    python -m study.run_audit

Writes results/run_audit.md and .json.
"""
import json, os, statistics

from . import evaluate

RESULTS = evaluate.RESULTS
TOOLS = ["compare", "leaders", "sample_examples", "similar_launches", "add_feature", "train_xgb", "suggest_checklist", "evaluate"]
MAX_TURNS, BUDGET = 40, 5.0  # study.agent's defaults, used for every run


def calls_of(folder):
    path = os.path.join(folder, "tool_calls.jsonl")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def runs(full_only=True):
    """(wallet, kind, playbook, run, tool calls) for every run of the agent; with full_only, the runs with
    no column group hidden."""
    out = []
    for wallet, kind in evaluate.wallets():
        for mode, hide, stamp, playbook, run in evaluate.runs_of(wallet):
            if mode == "agent" and not (full_only and hide):
                folder = "agent" + "".join(f"-{h}" for h in hide) + f"-{stamp}"
                out.append((wallet, kind, playbook, run, calls_of(os.path.join(RESULTS, wallet, folder))))
    return out


def facts(playbook, run, calls):
    """One run in numbers."""
    tools = [c["tool"] for c in calls]
    tests = [i for i, t in enumerate(tools) if t == "evaluate"]
    model = [i for i, t in enumerate(tools) if t == "train_xgb"]
    samples = [c for c in calls if c["tool"] == "sample_examples"]
    return {
        "turns": run.get("turns"), "cost": run.get("cost_usd"), "minutes": (run.get("seconds") or 0) / 60,
        "calls": len(tools), **{t: tools.count(t) for t in TOOLS},
        "first_model_call": model[0] + 1 if model else None,
        "model_after_a_feature": sum("add_feature" in tools[:i] for i in model),
        "model_after_a_test": sum("evaluate" in tools[:i] for i in model),
        "tests_in_a_row": sum(b == a + 1 for a, b in zip(tests, tests[1:])), "test_pairs": max(0, len(tests) - 1),
        "samples_of_skipped": sum((c.get("args") or {}).get("label") == 0 for c in samples),
        "rules": len(playbook.get("rules") or []), "features": len(playbook.get("features") or []),
    }


def summary(rows):
    """The agent's runs: means, the largest values, and totals."""
    mean = lambda k: statistics.mean(r[k] for r in rows)
    total = lambda k: sum(r[k] for r in rows)
    firsts = [r["first_model_call"] for r in rows if r["first_model_call"]]
    return {
        "runs": len(rows), "turns": mean("turns"), "most_turns": max(r["turns"] for r in rows),
        "cost": mean("cost"), "most_cost": max(r["cost"] for r in rows), "minutes": mean("minutes"), "calls": mean("calls"),
        "per_tool": {t: mean(t) for t in TOOLS}, "model_calls": total("train_xgb"),
        "first_model_call": statistics.median(firsts) if firsts else None,
        "model_after_a_feature": total("model_after_a_feature"), "model_after_a_test": total("model_after_a_test"),
        "tests_in_a_row": total("tests_in_a_row"), "test_pairs": total("test_pairs"),
        "samples": total("sample_examples"), "samples_of_skipped": total("samples_of_skipped"),
        "rules": mean("rules"), "features": mean("features"),
    }


def falls(found):
    """Mean precision and recall on the training weeks and on the held-out weeks, by way of scoring and
    kind of wallet. A playbook fitted too closely to the rows it was written on scores lower on held-out
    weeks."""
    out = {}
    for way, key in (("each coin alone", "playbook"), ("one pick per moment", "one_pick")):
        for group, kinds in (("people", ("human",)), ("bots", ("bot", "copytrader"))):
            got = [(p["scores"]["train"][key], p["scores"]["holdout"][key]) for _, kind, p, _, _ in found
                   if kind in kinds and key in p["scores"]["train"]]
            if not got:
                continue
            m = lambda part, k: statistics.mean(g[part][k] for g in got if g[part][k] is not None)
            out.setdefault(way, {})[group] = {"train": {k: m(0, k) for k in ("precision", "recall")},
                                              "holdout": {k: m(1, k) for k in ("precision", "recall")}}
    return out


def every_call():
    """Calls per tool over every agent run, the runs with a column group hidden included."""
    found = runs(full_only=False)
    tools = [c["tool"] for *_, calls in found for c in calls]
    return {"runs": len(found), "calls": len(tools), "per_tool": {t: tools.count(t) for t in TOOLS}}


def markdown(s, fall, every):
    row = lambda label, value: f"| {label} | {value} |"
    lines = [
        "# How the agent worked",
        "",
        "Read from run.json and tool_calls.jsonl of every full run (no column group hidden). The agent is Claude",
        f"Opus 5.5 at high effort, with {MAX_TURNS} turns and ${BUDGET:.0f} a run at most.",
        "",
        "| | the agent |", "|---|---|",
        row("Runs", s["runs"]),
        row(f"Turns used, mean (most; {MAX_TURNS} allowed)", f"{s['turns']:.1f} ({s['most_turns']})"),
        row(f"Dollars spent, mean (most; ${BUDGET:.0f} allowed)", f"${s['cost']:.2f} (${s['most_cost']:.2f})"),
        row("Minutes, mean", f"{s['minutes']:.1f}"),
        row("Tool calls a run", f"{s['calls']:.1f}"),
    ]
    lines += [row(f"… `{t}`", f"{s['per_tool'][t]:.1f}") for t in TOOLS]
    lines += [
        row("`train_xgb`: calls in all", s["model_calls"]),
        row("… the first one is tool call number (median)", f"{s['first_model_call']:g}"),
        row("… made after the agent had added a feature", s["model_after_a_feature"]),
        row("… made after the agent had tested a checklist", s["model_after_a_test"]),
        row("A test followed at once by another test, nothing looked at between", f"{s['tests_in_a_row']} of {s['test_pairs']}"),
        row("`sample_examples` calls; of them asking for skipped coins only", f"{s['samples']}; {s['samples_of_skipped']}"),
        row("Features in the submitted playbook", f"{s['features']:.1f}"),
        row("Signs in the submitted playbook", f"{s['rules']:.1f}"),
        "",
        "Every test (`evaluate`) also reports how often XGBoost picks the bought coin where the checklist went",
        "wrong, so the agent reads the model's view at each test, not only when it calls `train_xgb`.",
        "",
        f"Over all {every['runs']} agent runs, the runs with a column group hidden included: {every['calls']} tool calls ("
        + ", ".join(f"`{t}` {n}" for t, n in sorted(every["per_tool"].items(), key=lambda kv: -kv[1])) + ").",
        "",
        "## From the weeks it wrote on to the held-out weeks",
        "",
        "Precision / recall, means over runs. The training weeks include the validation weeks.",
        "",
        "| scored | wallets | training weeks | held-out weeks | change in precision, recall (points) |", "|---|---|---|---|---|",
    ]
    for way, groups in fall.items():
        for group, v in groups.items():
            t, h = v["train"], v["holdout"]
            lines.append(f"| {way} | {group} | {t['precision'] * 100:.0f}% / {t['recall'] * 100:.0f}% | "
                         f"{h['precision'] * 100:.0f}% / {h['recall'] * 100:.0f}% | "
                         f"{(h['precision'] - t['precision']) * 100:+.1f}, {(h['recall'] - t['recall']) * 100:+.1f} |")
    return "\n".join(lines) + "\n"


def main():
    found = runs()
    s = summary([facts(p, r, c) for _, _, p, r, c in found])
    fall, every = falls(found), every_call()
    with open(os.path.join(RESULTS, "run_audit.json"), "w", encoding="utf-8") as f:
        json.dump({"agent": s, "train_to_holdout": fall, "every_run": every}, f, indent=2)
    text = markdown(s, fall, every)
    with open(os.path.join(RESULTS, "run_audit.md"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
