"""The report's tables as LaTeX, built from the result files so no number is copied by hand:
results/evaluation.csv, results/uncertainty.json, results/compare.json, results/<wallet>/baseline*.json,
the agent runs' run.json, playbook.json and tool_calls.jsonl, and data/final/<wallet>_audit.md and
_chain_gaps.txt.

Writes results/report_tables/*.tex (tables ready for \\input, and files of \\newcommand macros for the
numbers the text quotes).

    python -m study.report_tables
"""
import csv, glob, json, os, re, statistics, tomllib

from . import evaluate, run_audit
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
    ("‑", "-"), ("×", "$\\times$"), ("≈", "$\\approx$"), ("–", "--"), ("—", "---"), ("…", "\\ldots{}"),
    ("’", "'"), ("‘", "`"), ("“", "``"), ("”", "''"),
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
    with open(os.path.join(evaluate.RESULTS, "dune_misses.json"), encoding="utf-8") as f:
        saved_misses = json.load(f)
    by = {r["wallet"]: r for r in ev}
    ws = ordered([{"wallet": w["name"], "kind": w["kind"], "cfg": w} for w in cfg["wallets"] if not w.get("exclude")])
    for w in ws:
        c, r = w["cfg"], by.get(w["wallet"], {})
        start, end = c.get("start") or window["start"], c.get("end") or window["end"]
        from datetime import date
        days = (date.fromisoformat(end) - date.fromisoformat(start)).days
        base = evaluate.baseline_of(w["wallet"]) or {}
        gaps = os.path.join(FINAL, f"{w['wallet']}_chain_gaps.txt")
        miss = saved_misses.get(w["wallet"], "--").replace("%", r"\%")  # without the collected data: the audit's saved figure
        if os.path.exists(gaps):
            m = re.search(r"([\d.]+)% missing", open(gaps, encoding="utf-8").read())
            miss = f"{float(m.group(1)):.1f}\\%" if m else "not checkable"
        buys = f"{int(float(r['holdout_buys'])):,}" if r.get("holdout_buys") else "--"
        held = f"{buys} ({r.get('holdout_groups')} {r.get('holdout_unit')}{'s' if str(r.get('holdout_groups')) != '1' else ''})"
        lines.append(f"{w['wallet']} & {w['kind']} & {days} & {base.get('moments_in_file', '--'):,} & {pct(r.get('set_aside_share'))}\\% & {held} & {miss} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    return "\n".join(lines)


def main_table(ev, unc):
    """The agent's playbooks on held-out time, wallet by wallet, both ways, beside XGBoost's picks."""
    by_u = {w["wallet"]: w for w in unc["wallets"]}
    lines = [
        "\\begin{table*}[t]", "\\centering",
        "\\caption{Held-out results of the agent's playbooks: precision (P) and recall (R) in \\%, the mean of two runs, with the 95\\% "
        "range over held-out days in brackets. \\emph{Each coin alone}: a coin is a predicted buy when its score reaches the playbook's "
        "first cut-off; unexplained $=1-$R. \\emph{One pick}: the playbook's top-scoring coin of a moment, when it reaches the second "
        "cut-off. \\emph{XGBoost picks}: how often the model ranks the bought coin first among the coins of its moment (chance is about "
        "9\\%; the same model on shuffled labels in parentheses).}",
        "\\label{tab:main}", "\\small", "\\setlength{\\tabcolsep}{4pt}",
        "\\begin{tabular}{llrrllrllr}", "\\toprule",
        " & & \\multicolumn{2}{c}{XGBoost} & \\multicolumn{3}{c}{Agent, each coin alone} & \\multicolumn{2}{c}{Agent, one pick} & \\\\",
        "\\cmidrule(lr){3-4}\\cmidrule(lr){5-7}\\cmidrule(lr){8-9}",
        "Wallet & Kind & picks & (shuf.) & P & R & unexpl. & P & R & Signs \\\\", "\\midrule",
    ]
    cell = lambda c, m: f"{pct(c.get(m))} {rng(c.get(m + '_95'))}" if c else "--"
    for r in ordered(ev):
        agent = by_u.get(r["wallet"], {}).get("conditions", {}).get("agent", {})
        a, p = agent.get("alone", {}), agent.get("pick", {})
        lines.append(" & ".join([
            r["wallet"], r["kind"], pct(r.get("xgb_picks")), f"({pct(r.get('xgb_shuffled_picks'))})",
            cell(a, "precision"), cell(a, "recall"), pct(1 - a["recall"]) if a.get("recall") is not None else "--",
            cell(p, "precision"), cell(p, "recall"),
            f"{float(r['agent_rules']):.1f}" if r.get("agent_rules") else "--",
        ]) + " \\\\")
    lines += ["\\midrule"]
    mean = lambda vals: statistics.mean(vals) if vals else None
    for kind in ("bot", "copytrader", "human"):
        rs = [r for r in ev if r["kind"] == kind]
        us = [by_u[r["wallet"]]["conditions"]["agent"] for r in rs if "agent" in by_u.get(r["wallet"], {}).get("conditions", {})]
        lines.append(" & ".join([
            f"\\emph{{mean, {kind}s}}" if len(rs) > 1 else f"\\emph{{{kind}}}", f"({len(rs)})",
            pct(mean([float(r["xgb_picks"]) for r in rs if r.get("xgb_picks")])), "",
            pct(mean([c["alone"]["precision"] for c in us])), pct(mean([c["alone"]["recall"] for c in us])),
            pct(mean([1 - c["alone"]["recall"] for c in us])),
            pct(mean([c["pick"]["precision"] for c in us])), pct(mean([c["pick"]["recall"] for c in us])),
            f"{mean([float(r['agent_rules']) for r in rs if r.get('agent_rules')]):.1f}" if any(r.get("agent_rules") for r in rs) else "",
        ]) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    return "\n".join(lines)


def ablation_table(ev, unc):
    by_u = {w["wallet"]: w for w in unc["wallets"]}
    lines = [
        "\\begin{table*}[t]", "\\centering",
        "\\caption{Ablations: points of held-out F1, the agent with a column group hidden (one run) minus the full agent "
        "(mean of two runs), with the 95\\% range over held-out days, for each way of scoring. \\emph{Spread}: the gap in F1 "
        "between the full agent's own two runs (each coin alone / one pick).}",
        "\\label{tab:ablations}", "\\small", "\\setlength{\\tabcolsep}{4pt}",
        "\\begin{tabular}{lllllr}", "\\toprule",
        " & \\multicolumn{2}{c}{Without off-chain} & \\multicolumn{2}{c}{Without copy-trading} & \\\\",
        "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}",
        "Wallet & Each coin alone & One pick & Each coin alone & One pick & Spread \\\\", "\\midrule",
    ]
    for r in ordered(ev):
        c = by_u.get(r["wallet"], {}).get("conditions", {})
        cells = []
        for key in ("agent-without-offchain", "agent-without-copytrading"):
            for way in ("alone", "pick"):
                k = (c.get(key) or {}).get(way, {})
                cells.append(signed(k.get("f1_minus_agent"), k.get("f1_minus_agent_95")))
        gap = lambda runs: f"{(max(runs) - min(runs)) * 100:.0f}" if len(runs) > 1 else "--"
        agent = c.get("agent") or {}
        spread = " / ".join(gap((agent.get(way) or {}).get("f1_runs") or []) for way in ("alone", "pick"))
        lines.append(f"{r['wallet']} & " + " & ".join(cells) + f" & {spread} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    return "\n".join(lines)


CONDITION_NAMES = {("agent", ()): "Agent", ("agent", ("offchain",)): "Agent, no off-chain",
                   ("agent", ("copytrading",)): "Agent, no copy-trading", ("single-prompt", ()): "Single prompt"}


def study_runs():
    """{condition name: [run.json of each of its runs]} for the runs the report uses (evaluate.runs_of)."""
    per = {}
    for wallet, _ in evaluate.wallets():
        for mode, hide, _, _, run in evaluate.runs_of(wallet):
            name = CONDITION_NAMES.get((mode, hide))
            if name and run.get("model") not in (None, "fake"):
                per.setdefault(name, []).append(run)
    return per


def cost_table(per):
    lines = [
        "\\begin{table}[t]", "\\centering",
        "\\caption{Cost and time per run (Claude Opus 5.5; medians, cost as mean). XGBoost runs locally in under a minute per wallet.}",
        "\\label{tab:cost}", "\\small",
        "\\begin{tabular}{lrrrr}", "\\toprule", "Condition & Runs & US\\$ & Minutes & Turns \\\\", "\\midrule",
    ]
    for name in CONDITION_NAMES.values():
        rs = per.get(name, [])
        if not rs:
            continue
        cost = statistics.mean(r.get("cost_usd") or 0 for r in rs)
        mins = statistics.median((r.get("seconds") or 0) / 60 for r in rs)
        turns = statistics.median(r.get("turns") or 0 for r in rs)
        lines.append(f"{name} & {len(rs)} & {cost:.2f} & {mins:.1f} & {turns:.0f} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    return "\n".join(lines)


TOOL_NOTES = [
    ("compare", "Bought against skipped coins on any columns (``X\\% of buys vs.\\ Y\\% of skipped'')"),
    ("evaluate", "Scores a draft checklist on the weeks explored and on the validation weeks, and says where XGBoost disagrees; also submits the final one"),
    ("add_feature", "A new column from a small Python function"),
    ("sample_examples", "Example rows"),
    ("train_xgb", "XGBoost on the weeks explored: the columns it relies on most, and which way each points"),
    ("suggest_checklist", "A first checklist from the rule learner: the bar to beat"),
    ("leaders", "The wallets it buys right behind, and how often it follows each"),
    ("similar_launches", "Example rows beside the recent launches most similar by name, from the vector index"),
]


def tools_table(every):
    """The agent's tools and how often each was called, over every agent run (run_audit.every_call)."""
    lines = [
        "\\begin{table}[t]", "\\centering",
        "\\caption{The agent's eight tools, and how often each was called in %d agent runs (%s calls).}"
        % (every["runs"], f"{every['calls']:,}".replace(",", "{,}")),
        "\\label{tab:tools}", "\\small", "\\setlength{\\tabcolsep}{4pt}",
        "\\begin{tabular}{p{0.385\\columnwidth}p{0.415\\columnwidth}r}", "\\toprule", "Tool & What it does & Calls \\\\", "\\midrule",
    ]
    for tool, note in sorted(TOOL_NOTES, key=lambda t: -every["per_tool"].get(t[0], 0)):
        lines.append(f"\\texttt{{{esc(tool)}}} & {note} & {every['per_tool'].get(tool, 0)} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}"]
    return "\n".join(lines)


def playbook_appendix(cfg):
    """Every wallet's latest full-agent playbook: its one-sentence summary, each sign with its points and
    its held-out scores, and the two cut-offs."""
    out = []
    ws = ordered([{"wallet": w["name"], "kind": w["kind"]} for w in cfg["wallets"] if not w.get("exclude")])
    for w in ws:
        runs = [r for r in evaluate.runs_of(w["wallet"]) if (r[0], r[1]) == ("agent", ())]
        if not runs:
            continue
        mode, hide, stamp, playbook, run = runs[-1]
        m = re.search(r"## In one sentence\s*\n(.+?)\n", run.get("summary", ""))
        held = playbook["scores"]["holdout"]
        p, o, th = held["playbook"], held.get("one_pick") or {}, playbook.get("thresholds") or {}
        scores = f"each coin alone P {pct(p['precision'])}\\%, R {pct(p['recall'])}\\%"
        if o:
            scores += f"; one pick P {pct(o.get('precision'))}\\%, R {pct(o.get('recall'))}\\%"
        out.append(f"\\paragraph*{{{w['wallet']} ({w['kind']}; run {stamp}; held-out: {scores})}}")
        if m:
            out.append(esc(m.group(1).strip()))
        out.append("\\begin{itemize}\\setlength\\itemsep{0pt}")
        for rule in playbook["rules"]:
            s = held["rules"].get(rule["name"], {})
            pts = rule.get("points", 1)
            out.append(f"\\item \\texttt{{{esc(rule['name'])}}} ({pts} point{'s' if pts != 1 else ''}): {esc(rule.get('description', ''))} "
                       f"(P {pct(s.get('precision'))}\\%, R {pct(s.get('recall'))}\\%)")
        out.append("\\end{itemize}")
        if th:
            total = sum(rule.get("points", 1) for rule in playbook["rules"])
            tie = f"; ties go to the higher \\texttt{{{esc(th['tie'])}}}" if th.get("tie") else ""
            out.append(f"Cut-offs, of {total} points: a coin counts as a buy at {th['buy_at']:g} or more; the top coin of a moment is "
                       f"taken at {th['pick_at']:g} or more{tie}.")
    return "\n".join(out)


SYSTEMS = [("busiest", "Busiest", "Busiest coin"), ("single", "Single", "Single prompt"), ("learner", "Learner", "Rule learner"),
           ("agent", "Agent", "Agent")]
PART_NAMES = {"holdout": ("Held", "Held-out weeks"), "later": ("Later", "Weeks after the study")}
WAY_NAMES = {"alone": ("Alone", "Each coin alone"), "pick": ("Pick", "One pick per moment")}
KIND_NAMES = {"bot": ("Bot", "Bot"), "copytrader": ("Copy", "Copy traders"), "human": ("Human", "Humans")}


def prf(m):
    return "--" if not m else f"{pct(m['precision'])} / {pct(m['recall'])} ({pct(m['f1'])})"


def compare_table(cmp):
    """Every system by kind of wallet, on the held-out weeks and on the weeks after the study, both ways."""
    s = cmp["summary"]
    lines = [
        "\\begin{table*}[t]", "\\centering",
        "\\caption{The agent beside its baselines, on the held-out weeks and on the weeks after the study (\\LaterSpan): precision / recall "
        "(F1) in \\%, means over the wallets with 30 or more buys in the part. \\emph{Each coin alone}: is this coin one the wallet buys? "
        "\\emph{One pick}: the playbook's one choice among the coins of a moment. \\emph{Busiest coin}: no rules, the moment's top coin by "
        "one buying column. The single prompt, the rule learner and the agent write the same kind of checklist. "
        "\\emph{XGBoost}: the model's precision when it is cut at the agent's recall.}",
        "\\label{tab:compare}", "\\small",
        "\\begin{tabular}{llccccc}", "\\toprule",
        " & Wallets & Busiest coin & Single prompt & Rule learner & Agent & XGBoost \\\\",
    ]
    for part, (_, part_title) in PART_NAMES.items():
        if part not in s["wallets"]:
            continue
        lines += ["\\midrule", f"\\multicolumn{{7}}{{l}}{{\\emph{{{part_title}}}}} \\\\"]
        for way, (_, way_title) in WAY_NAMES.items():
            first = True
            for kind in ("bot", "copytrader", "human"):
                m = s["means"].get(f"{part} {way} {kind}")
                if not m:
                    continue
                lines.append(" & ".join([way_title if first else "", f"{KIND_NAMES[kind][1]} ({s['wallets'][part][kind]})"]
                                        + [prf(m.get(key)) for key, _, _ in SYSTEMS] + [pct(m["xgboost"])]) + " \\\\")
                first = False
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    return "\n".join(lines)


def compare_wallets_table(cmp):
    """One pick per moment for every wallet: F1 on the held-out weeks and on the weeks after the study."""
    parts = [p for p in PART_NAMES if p in cmp["summary"]["wallets"]]
    shown = [s for s in SYSTEMS if s[0] != "busiest"]
    f1 = lambda r, key, part: pct(r[key][part]["pick"]["f1"]) if r.get(key) and part in r[key] else "--"
    n = len(shown) + 2
    lines = [
        "\\begin{table*}[t]", "\\centering",
        "\\caption{One pick per moment for every wallet: F1 (\\%) of each system, and the buys in each part. "
        "\\emph{XGB}: XGBoost's precision when it picks at the agent's recall. "
        f"$^\\dagger$Fewer than {evaluate.FEW_HELD_OUT} buys: left out of the means and tests.}}",
        "\\label{tab:comparewallets}", "\\small", "\\setlength{\\tabcolsep}{5pt}",
        "\\begin{tabular}{ll" + ("r" + "c" * (n - 1)) * len(parts) + "}", "\\toprule",
        " & " + "".join(f" & \\multicolumn{{{n}}}{{c}}{{{PART_NAMES[p][1]}}}" for p in parts) + " \\\\",
        "".join(f"\\cmidrule(lr){{{3 + n * i}-{2 + n * (i + 1)}}}" for i in range(len(parts))),
        "Wallet & Kind" + (" & Buys & " + " & ".join(short for _, short, _ in shown) + " & XGB") * len(parts) + " \\\\", "\\midrule",
    ]
    for r in ordered(cmp["wallets"]):
        cells = [r["wallet"], r["kind"]]
        for part in parts:
            if part not in r["buys"]:
                cells += ["--"] * n
                continue
            few = "$^\\dagger$" if r["buys"][part] < evaluate.FEW_HELD_OUT else ""
            cells += [f"{r['buys'][part]:,}{few}"] + [f1(r, key, part) for key, _, _ in shown] + [pct(r["xgboost"][part].get("pick_precision_at_recall"))]
        lines.append(" & ".join(cells) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table*}"]
    return "\n".join(lines)


def span(first, last):
    """'22 October to 16 November 2026' from two ISO dates."""
    from datetime import date
    a, b = date.fromisoformat(first), date.fromisoformat(last)
    left = f"{a.day} {a:%B}" + (f" {a.year}" if a.year != b.year else "")
    return f"{left} to {b.day} {b:%B} {b.year}"


def p_text(p):
    return "$p<0.001$" if p < 0.001 else f"$p={p:.3f}$"


def compare_macros(cmp):
    """\\newcommand macros for every mean and test of the comparison, so the text quotes them exactly:
    \\Mean<Part><Way><Kind><System><P|R|F>, \\Mean<Part><Way><Kind>Model and
    \\Test<Part><Way><A>Vs<B><Wins|N|Gap|P>."""
    s = cmp["summary"]
    short = {key: name for key, name, _ in SYSTEMS}
    lines = []
    if s.get("later_from"):
        lines.append(f"\\newcommand{{\\LaterSpan}}{{{span(s['later_from'], s['later_to'])}}}")
        lines.append(f"\\newcommand{{\\LaterWallets}}{{{sum(s['wallets']['later'].values())}}}")
    for name, m in s["means"].items():
        part, way, kind = name.split()
        stem = f"\\Mean{PART_NAMES[part][0]}{WAY_NAMES[way][0]}{KIND_NAMES[kind][0]}"
        for key, system, _ in SYSTEMS:
            if m.get(key):
                lines += [f"\\newcommand{{{stem}{system}{letter}}}{{{pct(m[key][field])}}}"
                          for letter, field in (("P", "precision"), ("R", "recall"), ("F", "f1"))]
        lines.append(f"\\newcommand{{{stem}Model}}{{{pct(m['xgboost'])}}}")
    for name, t in s["tests"].items():
        if not t:
            continue
        part, way, a, _, b = name.split()
        stem = f"\\Test{PART_NAMES[part][0]}{WAY_NAMES[way][0]}{short[a]}Vs{short[b]}"
        lines += [f"\\newcommand{{{stem}Wins}}{{{t['higher']}}}", f"\\newcommand{{{stem}N}}{{{t['wallets']}}}",
                  f"\\newcommand{{{stem}Gap}}{{{t['mean_gap'] * 100:+.1f}}}", f"\\newcommand{{{stem}P}}{{{p_text(t['sign_test_p'])}}}"]
    return "\n".join(lines)


def number_macros(ev, per, audit, every):
    """\\newcommand macros for numbers the text quotes outside the comparison: XGBoost's picks by kind of
    wallet, how the agent worked (results/run_audit.json), and what each condition cost."""
    mean = lambda vals: statistics.mean(vals) if vals else None
    lines = []
    for kind, (short, _) in KIND_NAMES.items():
        rs = [r for r in ev if r["kind"] == kind]
        lines.append(f"\\newcommand{{\\Picks{short}}}{{{pct(mean([float(r['xgb_picks']) for r in rs if r.get('xgb_picks')]))}}}")
        signs = [float(r["agent_rules"]) for r in rs if r.get("agent_rules")]
        if signs:
            lines.append(f"\\newcommand{{\\Signs{short}}}{{{mean(signs):.0f}}}")
    shuffled = [float(r["xgb_shuffled_picks"]) for r in ev if r.get("xgb_shuffled_picks")]
    if shuffled:
        lines += [f"\\newcommand{{\\ShuffledLow}}{{{pct(min(shuffled))}}}", f"\\newcommand{{\\ShuffledHigh}}{{{pct(max(shuffled))}}}"]
    if audit:
        a = audit["agent"]
        lines += [
            f"\\newcommand{{\\AgentRuns}}{{{a['runs']}}}", f"\\newcommand{{\\AgentTurns}}{{{a['turns']:.0f}}}",
            f"\\newcommand{{\\AgentMostTurns}}{{{a['most_turns']}}}", f"\\newcommand{{\\AgentCost}}{{{a['cost']:.2f}}}",
            f"\\newcommand{{\\AgentMostCost}}{{{a['most_cost']:.2f}}}", f"\\newcommand{{\\AgentMinutes}}{{{a['minutes']:.0f}}}",
            f"\\newcommand{{\\AgentCalls}}{{{a['calls']:.0f}}}", f"\\newcommand{{\\AgentTests}}{{{a['per_tool']['evaluate']:.0f}}}",
            f"\\newcommand{{\\AgentSigns}}{{{a['rules']:.0f}}}", f"\\newcommand{{\\AgentFeatures}}{{{a['features']:.0f}}}",
        ]
    lines += [f"\\newcommand{{\\EveryRuns}}{{{every['runs']}}}", f"\\newcommand{{\\EveryCalls}}{{{every['calls']:,}}}".replace(",", "{,}")]
    for name, word in (("Agent", "Full"), ("Agent, no off-chain", "NoOffchain"), ("Agent, no copy-trading", "NoCopy"), ("Single prompt", "Single")):
        rs = per.get(name, [])
        if rs:
            lines += [f"\\newcommand{{\\Runs{word}}}{{{len(rs)}}}",
                      f"\\newcommand{{\\Cost{word}}}{{{statistics.mean(r.get('cost_usd') or 0 for r in rs):.2f}}}",
                      f"\\newcommand{{\\Spend{word}}}{{{sum(r.get('cost_usd') or 0 for r in rs):.0f}}}"]
    return "\n".join(lines)


def main():
    with open(CONFIG, "rb") as f:
        cfg = tomllib.load(f)
    with open(os.path.join(RESULTS, "evaluation.csv"), encoding="utf-8") as f:
        ev = list(csv.DictReader(f))
    with open(os.path.join(RESULTS, "uncertainty.json"), encoding="utf-8") as f:
        unc = json.load(f)
    os.makedirs(OUT, exist_ok=True)
    per, every = study_runs(), run_audit.every_call()
    audit = evaluate.load_json(os.path.join(RESULTS, "run_audit.json"))  # study.run_audit; absent until it has run
    tables = [("wallets", wallets_table(cfg, ev)), ("main", main_table(ev, unc)), ("ablations", ablation_table(ev, unc)),
              ("cost", cost_table(per)), ("tools", tools_table(every)), ("playbooks", playbook_appendix(cfg)),
              ("numbers", number_macros(ev, per, audit if audit and "agent" in audit else None, every))]
    cmp = evaluate.load_json(os.path.join(RESULTS, "compare.json"))  # study.compare; absent until it has run
    if isinstance(cmp, dict):
        tables += [("compare", compare_table(cmp)), ("compare_wallets", compare_wallets_table(cmp)), ("compare_macros", compare_macros(cmp))]
    for name, text in tables:
        with open(os.path.join(OUT, f"{name}.tex"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        print(f"-> {os.path.join(OUT, name)}.tex")


if __name__ == "__main__":
    main()
