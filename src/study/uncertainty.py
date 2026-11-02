"""How far to trust the evaluation table. Every finished playbook is scored again on held-out time,
and its precision and recall get 95% ranges from resampling whole held-out days (hours, when the
held-out part is hours): rows on one day share the market of that day, so resampling single rows
would make the ranges too narrow. The same resamples are used for every playbook of a wallet, so the
gap between two of them gets its own range. Then, across wallets, whether the agent beats the single
prompt: a sign test and a Wilcoxon signed-rank test over the wallets.

The agent's score is the mean of its repeat runs on the wallet. The ranges cover which days were held
out, not the spread between runs; that spread is shown beside them.

Writes results/uncertainty.md and results/uncertainty.json. No model calls.

    python -m study.uncertainty [--only name,name] [--resamples 2000]
"""
import argparse, json, os

import numpy as np
from scipy import stats

from . import data, evaluate, judge

RESULTS = evaluate.RESULTS


def blocks(t, unit):
    """Each held-out row's resampling block: its day, or its hour when whole hours are held out."""
    t = t.dt.tz_localize(None)
    return (t.dt.floor("h") if unit == "hour" else t.dt.floor("D")).astype(str).to_numpy()


def per_block(fired, labels, block_ids, n_blocks):
    """(says yes, of which bought, buys) summed per block."""
    yes = np.bincount(block_ids, weights=fired, minlength=n_blocks)
    hits = np.bincount(block_ids, weights=fired & labels, minlength=n_blocks)
    buys = np.bincount(block_ids, weights=labels, minlength=n_blocks)
    return yes, hits, buys


def ratio(num, den):
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den > 0, num / np.where(den > 0, den, 1), np.nan)


def scores(w, yes, hits, buys):
    """Precision and recall under block weights w (one row per resample, or a single vector)."""
    return ratio(w @ hits, w @ yes), ratio(w @ hits, w @ buys)


def wallet_ranges(name, resamples, rng):
    df, _, holdout, unit, _ = data.prepare(name)
    labels = df.loc[holdout, "label"].to_numpy().astype(bool)
    names, block_ids = np.unique(blocks(df.loc[holdout, "t"], unit), return_inverse=True)
    weights = rng.multinomial(len(names), np.full(len(names), 1 / len(names)), size=resamples).astype(float)
    point = np.ones(len(names))
    out = {"wallet": name, "blocks": len(names), "block": "hour" if unit == "hour" else "day",
           "holdout_buys": int(labels.sum()), "conditions": {}}
    got = {}
    for mode, hide, stamp, playbook, run in evaluate.runs_of(name):
        if run.get("seed", 0) != 0:
            continue
        fired, problems = judge.fire(df, {"holdout": holdout}, hide, playbook.get("features"), playbook.get("rules"))
        rules = list(fired["holdout"].values())
        any_rule = np.any(np.vstack([np.asarray([bool(v) for v in f]) for f in rules]), axis=0) if rules else np.zeros(len(labels), bool)
        sums = per_block(any_rule, labels, block_ids, len(names))
        recorded = (playbook.get("scores") or {}).get("holdout", {}).get("playbook", {})
        p, r = scores(point, *sums)
        if recorded.get("precision") is not None and abs(float(p) - recorded["precision"]) > 0.002:
            print(f"  {name} {mode} {hide} {stamp}: rescored precision {float(p):.3f} vs recorded {recorded['precision']}", flush=True)
        key = mode + ("-without-" + "-".join(hide) if hide else "")
        got.setdefault(key, []).append((stamp, sums, problems))
    for key, runs in got.items():
        p_runs = np.array([scores(point, *s)[0] for _, s, _ in runs])
        r_runs = np.array([scores(point, *s)[1] for _, s, _ in runs])
        p_boot = np.nanmean(np.vstack([scores(weights, *s)[0] for _, s, _ in runs]), axis=0)
        r_boot = np.nanmean(np.vstack([scores(weights, *s)[1] for _, s, _ in runs]), axis=0)
        out["conditions"][key] = {
            "runs": [stamp for stamp, _, _ in runs],
            "precision": float(np.nanmean(p_runs)), "recall": float(np.nanmean(r_runs)),
            "precision_runs": [float(x) for x in p_runs], "recall_runs": [float(x) for x in r_runs],
            "precision_95": [float(x) for x in np.nanpercentile(p_boot, [2.5, 97.5])],
            "recall_95": [float(x) for x in np.nanpercentile(r_boot, [2.5, 97.5])],
            "problems": sorted({k for _, _, pr in runs for k in pr}),
            "_p_boot": p_boot, "_r_boot": r_boot,
        }
    base = out["conditions"].get("agent")
    for key, c in out["conditions"].items():
        if key == "agent" or not base:
            continue
        for m in ("precision", "recall"):
            d = c[f"_{m[0]}_boot"] - base[f"_{m[0]}_boot"]
            c[f"{m}_minus_agent"] = c[m] - base[m]
            c[f"{m}_minus_agent_95"] = [float(x) for x in np.nanpercentile(d, [2.5, 97.5])]
    return out


def pct(x):
    return "—" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x * 100:.0f}%"


def span(lo_hi):
    return f"{lo_hi[0] * 100:.0f}–{lo_hi[1] * 100:.0f}" if lo_hi else "—"


def signed(x, lo_hi):
    return f"{x * 100:+.0f} ({lo_hi[0] * 100:+.0f} to {lo_hi[1] * 100:+.0f})"


def paired_tests(rows, key, metric):
    """Across wallets: agent minus `key` on `metric`, with a sign test and a Wilcoxon signed-rank test."""
    diffs = [r["conditions"]["agent"][metric] - r["conditions"][key][metric] for r in rows
             if "agent" in r["conditions"] and key in r["conditions"]]
    diffs = np.array(diffs)
    if len(diffs) < 3:
        return None
    wins = int((diffs > 0).sum())
    sign_p = stats.binomtest(wins, int((diffs != 0).sum()), 0.5).pvalue if (diffs != 0).any() else 1.0
    wil_p = stats.wilcoxon(diffs).pvalue if (diffs != 0).any() else 1.0
    return {"wallets": len(diffs), "agent_higher": wins, "mean_gap": float(diffs.mean()),
            "median_gap": float(np.median(diffs)), "sign_test_p": float(sign_p), "wilcoxon_p": float(wil_p)}


def markdown(rows, tests, resamples):
    kinds = dict(evaluate.wallets())
    lines = [
        "# How far to trust the evaluation table",
        "",
        f"Each playbook scored again on held-out time. 95% ranges come from {resamples:,} resamples of whole held-out",
        "days (hours for 9qz7, whose held-out part is hours), the same resamples for every playbook of a wallet, so",
        "a gap between two playbooks has its own range. The agent's numbers are the mean of its repeat runs; *runs*",
        "lists each run, which the ranges do not cover (they cover which days were held out).",
        "",
        "## The agent against the single prompt",
        "",
        "| wallet | kind | held-out buys | agent P | 95% | runs | agent R | 95% | runs | single prompt P | 95% | R | 95% | R gap, agent minus single |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        a, s = r["conditions"].get("agent"), r["conditions"].get("single-prompt")
        if not a:
            continue
        gap = "—"
        if s:
            g = s.get("recall_minus_agent")
            gap = signed(-g, [-s["recall_minus_agent_95"][1], -s["recall_minus_agent_95"][0]]) if g is not None else "—"
        lines.append(" | ".join([
            f"| {r['wallet']}", kinds.get(r["wallet"], "?"), str(r["holdout_buys"]),
            pct(a["precision"]), span(a["precision_95"]), " / ".join(pct(x) for x in a["precision_runs"]),
            pct(a["recall"]), span(a["recall_95"]), " / ".join(pct(x) for x in a["recall_runs"]),
            pct(s and s["precision"]), span(s and s["precision_95"]), pct(s and s["recall"]), span(s and s["recall_95"]),
            gap + " |",
        ]))
    lines += ["", "Across wallets (each wallet counts once):", ""]
    for (key, metric), t in tests.items():
        if not t:
            continue
        lines.append(f"- **{metric}, agent vs {key}:** the agent is higher on {t['agent_higher']} of {t['wallets']} wallets; "
                     f"mean gap {t['mean_gap'] * 100:+.1f} points, median {t['median_gap'] * 100:+.1f}; "
                     f"sign test p = {t['sign_test_p']:.3f}, Wilcoxon signed-rank p = {t['wilcoxon_p']:.3f}.")
    lines += [
        "",
        "## Ablations: the change from hiding a group of columns",
        "",
        "Points of precision and recall, the ablated agent (one run) minus the full agent (mean of runs), with the",
        "95% range of that gap over held-out days. A gap smaller than the spread between the full agent's own runs",
        "is not evidence that the columns matter.",
        "",
        "| wallet | kind | without off-chain P | R | without copy-trading P | R | full agent's own run spread, P |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        a = r["conditions"].get("agent")
        if not a:
            continue
        cells = []
        for key in ("agent-without-offchain", "agent-without-copytrading"):
            c = r["conditions"].get(key)
            for m in ("precision", "recall"):
                cells.append(signed(c[f"{m}_minus_agent"], c[f"{m}_minus_agent_95"]) if c and f"{m}_minus_agent" in c else "—")
        pr_runs = a["precision_runs"]
        spread = f"{(max(pr_runs) - min(pr_runs)) * 100:.0f} points" if len(pr_runs) > 1 else "one run"
        lines.append(f"| {r['wallet']} | {kinds.get(r['wallet'], '?')} | " + " | ".join(cells) + f" | {spread} |")
    problems = [(r["wallet"], k, c["problems"]) for r in rows for k, c in r["conditions"].items() if c["problems"]]
    if problems:
        lines += ["", "Rule or feature code that failed on some held-out rows (those rows count as the rule saying no):", ""]
        lines += [f"- {w}, {k}: {', '.join(p)}" for w, k, p in problems]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="")
    ap.add_argument("--resamples", type=int, default=2000)
    a = ap.parse_args()
    only = {n for n in a.only.split(",") if n}
    path = os.path.join(RESULTS, "uncertainty.json")
    # With --only, the other wallets keep their earlier results, so one wallet can be redone in minutes.
    kept = {}
    if only and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            kept = {w["wallet"]: w for w in json.load(f)["wallets"]}
    rows = []
    for i, (name, _) in enumerate(evaluate.wallets()):
        if only and name not in only:
            if name in kept:
                rows.append(kept[name])
            continue
        print(f"{name}: scoring every playbook on held-out time", flush=True)
        # A generator per wallet, so a wallet's ranges do not depend on which others ran before it.
        r = wallet_ranges(name, a.resamples, np.random.default_rng(i))
        rows.append({**r, "conditions": {k: {kk: vv for kk, vv in c.items() if not kk.startswith("_")}
                                         for k, c in r["conditions"].items()}})
    tests = {(key, m): paired_tests(rows, key, m) for key in ("single-prompt",) for m in ("precision", "recall")}
    with open(os.path.join(RESULTS, "uncertainty.md"), "w", encoding="utf-8", newline="") as f:
        f.write(markdown(rows, tests, a.resamples))
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"wallets": rows, "tests": {f"{k} {m}": t for (k, m), t in tests.items()}}, f, indent=1)
    print(f"-> {os.path.join(RESULTS, 'uncertainty.md')}")


if __name__ == "__main__":
    main()
