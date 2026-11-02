"""The report's tables as LaTeX, built from the result files so no number is copied by hand:
results/evaluation.csv, results/uncertainty.json, results/<wallet>/baseline*.json, the agent runs'
run.json, and data/final/<wallet>_audit.md and _chain_gaps.txt.

Writes results/report_tables/*.tex (each a full table environment, ready for \\input).

    python -m study.report_tables
"""
import csv, glob, json, os, re, statistics, tomllib

from . import evaluate
from project_paths import CONFIG, DATA_DIR, ENV_FILE, ROOT

ROOT = evaluate.ROOT
RESULTS = evaluate.RESULTS
FINAL = os.path.join(DATA_DIR, "final")
OUT = os.path.join(RESULTS, "report_tables")
KIND_ORDER = {"bot": 0, "copytrader": 1, "human": 2}


def pct(x, digits=0):
    return "--" if x is None or x == "" else f"{float(x) * 100:.{digits}f}"


def rng(lo_hi):
    return f"\\scriptsize[{lo_hi[0] * 100:.0f},{lo_hi[1] * 100:.0f}]" if lo_hi else ""


def signed(x, lo_hi):
    if x is None:
        return "--"
    return f"${x * 100:+.0f}$ \\scriptsize[{lo_hi[0] * 100:+.0f},{lo_hi[1] * 100:+.0f}]"


LATEX = [
    ("\\", "\\textbackslash{}"), ("{", "\\{"), ("}", "\\}"), ("_", "\\_"), ("%", "\\%"), ("&", "\\&"), ("#", "\\#"),
    ("$", "\\$"), ("~", "\\textasciitilde{}"), ("^", "\\^{}"), ("<=", "$\\leq$"), (">=", "$\\geq$"), ("<", "$<$"),
    (">", "$>$"), ("≤", "$\\leq$"), ("≥", "$\\geq$"), ("→", "$\\rightarrow$"), ("·", "$\\cdot$"), ("−", "$-$"),
    ("‑", "-"), ("×", "$\\times$"), ("≈", "$\\approx$"),
]


LATEX_RE = re.compile("|".join(re.escape(a) for a, _ in sorted(LATEX, key=lambda p: -len(p[0]))))


def esc(s):
    """Text made safe for pdfLaTeX: its special characters, and the Unicode symbols it has no glyph for.
    One pass, so a replacement's own braces are not escaped again."""
    table = dict(LATEX)
    return LATEX_RE.sub(lambda m: table[m.group(0)], s)


def ordered(rows, key=lambda r: r):
    return sorted(rows, key=lambda r: (KIND_ORDER.get(key(r)["kind"], 9), key(r)["wallet"] != "decu", key(r)["wallet"]))


def wallets_table(cfg, ev):
    window = cfg["window"]
    lines = [
        "\\begin{table*}[t]", "\\centering", "\\caption{The twelve wallets. \\emph{Moments}: first buys in the file; \\emph{set aside}: buys no skipped coin could resemble (Sec.~\\ref{sec:setaside}); "
        "\\emph{held out}: buys scored on held-out time; \\emph{Dune misses}: first buys the chain shows but Dune lacks.}",
        "\\label{tab:wallets}", "\\small", "\\setlength{\\tabcolsep}{3pt}",
        "\\begin{tabular}{llrrrrl}", "\\toprule",
        "Wallet & Kind & Days & Moments & Set aside & Held out & Dune misses \\\\", "\\midrule",
    ]
    by = {r["wallet"]: r for r in ev}
    ws = ordered([{"wallet": w["name"], "kind": w["kind"], "cfg": w} for w in cfg["wallets"] if not w.get("exclude")])
    for w in ws:
        c, r = w["cfg"], by.get(w["wallet"], {})
        start, end = c.get("start") or window["start"], c.get("end") or window["end"]
        from datetime import date
        days = (date.fromisoformat(end) - date.fromisoformat(start)).days
        base = evaluate.baseline_of(w["wallet"]) or {}
        gaps = os.path.join(FINAL, f"{w['wallet']}_chain_gaps.txt")
        miss = "--"
        if os.path.exists(gaps):
            m = re.search(r"([\d.]+)% missing", open(gaps, encoding="utf-8").read())
            miss = f"{float(m.group(1)):.1f}\\%" if m else "not checkable"
        buys = f"{int(float(r['holdout_buys'])):,}" if r.get("holdout_buys") else "--"
        held = f"{buys} ({r.get('holdout_groups')} {r.get('holdout_unit')}{'s' if str(r.get('holdout_groups')) != '1' else ''})"
        lines.append(f"{w['wallet']} & {w['kind']} & {days} & {base.get('moments_in_file', '--'):,} & {pct(r.get('set_aside_share'))}\\% & {held} & {miss} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    return "\n".join(lines)


def main_table(ev, unc):
    by_u = {w["wallet"]: w for w in unc["wallets"]}
    lines = [
        "\\begin{table*}[t]", "\\centering",
        "\\caption{Held-out results. \\emph{XGBoost picks}: how often the model ranks the bought coin first among the coins of its moment "
        "(chance is about 9\\%; the same model on shuffled labels in parentheses). Agent: mean of two runs, with the 95\\% range over held-out days in brackets. "
        "Precision (P) and recall (R) are of the playbook as a whole (a coin is a predicted buy if any rule says yes); unexplained = 1 $-$ R.}",
        "\\label{tab:main}", "\\small",
        "\\begin{tabular}{llrrllrrrr}", "\\toprule",
        " & & \\multicolumn{2}{c}{XGBoost} & \\multicolumn{3}{c}{Agent (Claude Opus 5.5, 7 tools)} & \\multicolumn{2}{c}{Single prompt} & \\\\",
        "\\cmidrule(lr){3-4}\\cmidrule(lr){5-7}\\cmidrule(lr){8-9}",
        "Wallet & Kind & picks & (shuf.) & P & R & unexpl. & P & R & Rules \\\\", "\\midrule",
    ]
    for r in ordered(ev):
        u = by_u.get(r["wallet"], {}).get("conditions", {})
        a, s = u.get("agent", {}), u.get("single-prompt", {})
        lines.append(" & ".join([
            r["wallet"], r["kind"], pct(r.get("xgb_picks")), f"({pct(r.get('xgb_shuffled_picks'))})",
            f"{pct(a.get('precision'))} {rng(a.get('precision_95'))}", f"{pct(a.get('recall'))} {rng(a.get('recall_95'))}",
            pct(1 - a["recall"]) if a.get("recall") is not None else "--",
            pct(s.get("precision")), pct(s.get("recall")),
            f"{float(r['agent_rules']):.1f}" if r.get("agent_rules") else "--",
        ]) + " \\\\")
    lines += ["\\midrule"]
    for kind in ("bot", "copytrader", "human"):
        rs = [r for r in ev if r["kind"] == kind]
        us = [by_u[r["wallet"]]["conditions"] for r in rs if r["wallet"] in by_u]
        mean = lambda vals: statistics.mean(vals) if vals else None
        lines.append(" & ".join([
            f"\\emph{{mean, {kind}s}}" if len(rs) > 1 else f"\\emph{{{kind}}}", f"({len(rs)})",
            pct(mean([float(r["xgb_picks"]) for r in rs if r.get("xgb_picks")])), "",
            pct(mean([c["agent"]["precision"] for c in us if "agent" in c])), pct(mean([c["agent"]["recall"] for c in us if "agent" in c])),
            pct(mean([1 - c["agent"]["recall"] for c in us if "agent" in c])),
            pct(mean([c["single-prompt"]["precision"] for c in us if "single-prompt" in c])),
            pct(mean([c["single-prompt"]["recall"] for c in us if "single-prompt" in c])), "",
        ]) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    return "\n".join(lines)


def ablation_table(ev, unc):
    by_u = {w["wallet"]: w for w in unc["wallets"]}
    lines = [
        "\\begin{table*}[t]", "\\centering",
        "\\caption{Ablations: points of held-out precision and recall, the agent with a column group hidden (one run) minus the full agent "
        "(mean of two runs), with the 95\\% range over held-out days. \\emph{Spread}: the gap in precision between the full agent's own two runs.}",
        "\\label{tab:ablations}", "\\small", "\\setlength{\\tabcolsep}{2.5pt}",
        "\\begin{tabular}{lllllr}", "\\toprule",
        " & \\multicolumn{2}{c}{Without off-chain} & \\multicolumn{2}{c}{Without copy-trading} & \\\\",
        "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
        "Wallet & $\\Delta$P & $\\Delta$R & $\\Delta$P & $\\Delta$R & Spread \\\\", "\\midrule",
    ]
    for r in ordered(ev):
        c = by_u.get(r["wallet"], {}).get("conditions", {})
        cells = []
        for key in ("agent-without-offchain", "agent-without-copytrading"):
            k = c.get(key, {})
            for m in ("precision", "recall"):
                cells.append(signed(k.get(f"{m}_minus_agent"), k.get(f"{m}_minus_agent_95")))
        runs = c.get("agent", {}).get("precision_runs") or []
        spread = f"{(max(runs) - min(runs)) * 100:.0f}" if len(runs) > 1 else "--"
        lines.append(f"{r['wallet']} & " + " & ".join(cells) + f" & {spread} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    return "\n".join(lines)


def cost_table():
    per = {}
    for f in glob.glob(os.path.join(RESULTS, "*", "*", "run.json")):
        if "archive" in f:
            continue
        r = json.load(open(f, encoding="utf-8"))
        if r.get("mode") not in ("agent", "single-prompt") or r.get("model") is None:
            continue
        hide = tuple(r.get("hide") or ())
        name = {("agent", ()): "Agent", ("agent", ("offchain",)): "Agent, no off-chain",
                ("agent", ("copytrading",)): "Agent, no copy-trading", ("single-prompt", ()): "Single prompt"}.get((r["mode"], hide))
        if name:
            per.setdefault(name, []).append(r)
    lines = [
        "\\begin{table}[t]", "\\centering",
        "\\caption{Cost and time per run (Claude Opus 5.5; medians, cost as mean). XGBoost runs locally in under a minute per wallet.}",
        "\\label{tab:cost}", "\\small",
        "\\begin{tabular}{lrrrr}", "\\toprule", "Condition & Runs & US\\$ & Minutes & Turns \\\\", "\\midrule",
    ]
    for name in ("Agent", "Agent, no off-chain", "Agent, no copy-trading", "Single prompt"):
        rs = per.get(name, [])
        if not rs:
            continue
        cost = statistics.mean(r.get("cost_usd") or 0 for r in rs)
        mins = statistics.median((r.get("seconds") or 0) / 60 for r in rs)
        turns = statistics.median(r.get("turns") or 0 for r in rs)
        lines.append(f"{name} & {len(rs)} & {cost:.2f} & {mins:.1f} & {turns:.0f} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    return "\n".join(lines)


def playbook_appendix(cfg):
    """Every wallet's latest full-agent playbook: its one-sentence summary and each rule with its held-out scores."""
    out = []
    ws = ordered([{"wallet": w["name"], "kind": w["kind"]} for w in cfg["wallets"] if not w.get("exclude")])
    for w in ws:
        runs = [r for r in evaluate.runs_of(w["wallet"]) if (r[0], r[1]) == ("agent", ())]
        if not runs:
            continue
        mode, hide, stamp, playbook, run = runs[-1]
        m = re.search(r"## In one sentence\s*\n(.+?)\n", run.get("summary", ""))
        held = playbook["scores"]["holdout"]
        p = held["playbook"]
        out.append(f"\\paragraph*{{{w['wallet']} ({w['kind']}; run {stamp}; held-out P {pct(p['precision'])}\\%, R {pct(p['recall'])}\\%)}}")
        if m:
            out.append(esc(m.group(1).strip()))
        out.append("\\begin{itemize}\\setlength\\itemsep{0pt}")
        for rule in playbook["rules"]:
            s = held["rules"].get(rule["name"], {})
            out.append(f"\\item \\texttt{{{esc(rule['name'])}}}: {esc(rule.get('description', ''))} "
                       f"(P {pct(s.get('precision'))}\\%, R {pct(s.get('recall'))}\\%)")
        out.append("\\end{itemize}")
    return "\n".join(out)


def tests_macros(unc):
    """\\newcommand macros for the across-wallet tests, so the text quotes them exactly."""
    t = unc.get("tests", {})
    p_text = lambda p: "$p<0.001$" if p < 0.001 else f"$p={p:.3f}$"
    lines = []
    for key, name in (("single-prompt precision", "P"), ("single-prompt recall", "R")):
        v = t.get(key)
        if not v:
            continue
        lines += [
            f"\\newcommand{{\\Wins{name}}}{{{v['agent_higher']}}}",
            f"\\newcommand{{\\Wallets{name}}}{{{v['wallets']}}}",
            f"\\newcommand{{\\Gap{name}}}{{{v['mean_gap'] * 100:+.1f}}}",
            f"\\newcommand{{\\MedGap{name}}}{{{v['median_gap'] * 100:+.1f}}}",
            f"\\newcommand{{\\SignP{name}}}{{{p_text(v['sign_test_p'])}}}",
            f"\\newcommand{{\\WilP{name}}}{{{p_text(v['wilcoxon_p'])}}}",
        ]
    return "\n".join(lines)


def main():
    with open(CONFIG, "rb") as f:
        cfg = tomllib.load(f)
    with open(os.path.join(RESULTS, "evaluation.csv"), encoding="utf-8") as f:
        ev = list(csv.DictReader(f))
    with open(os.path.join(RESULTS, "uncertainty.json"), encoding="utf-8") as f:
        unc = json.load(f)
    os.makedirs(OUT, exist_ok=True)
    for name, text in (("wallets", wallets_table(cfg, ev)), ("main", main_table(ev, unc)), ("ablations", ablation_table(ev, unc)),
                       ("cost", cost_table()), ("playbooks", playbook_appendix(cfg)), ("tests", tests_macros(unc))):
        with open(os.path.join(OUT, f"{name}.tex"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        print(f"-> {os.path.join(OUT, name)}.tex")


if __name__ == "__main__":
    main()
