"""The evaluation table of the proposal: for every wallet, the playbook's precision and recall on
held-out time and the share of buys no rule explains, against XGBoost alone (the accuracy
ceiling, unreadable), the same model given examples in a single prompt without tools, and the
agent without the off-chain columns or without the copy-trading columns. Reads what the baseline
and the agent left in results/<wallet>/ (the mean over each condition's runs) and writes
results/evaluation.md and results/evaluation.csv.

    python -m study.evaluate [--all-runs]
"""
import argparse, csv, glob, json, os, re, tomllib

from project_paths import CONFIG, DATA_DIR, ENV_FILE, RESULTS_DIR, ROOT
RESULTS = RESULTS_DIR
FEW_HELD_OUT = 30  # held-out buys under this: one buy moves a score by over 3 points
RUN_DIR = re.compile(r"^(?P<mode>agent|single-prompt|fake)(?:-(?P<hide>[a-z-]+?))?-(?P<stamp>\d{8}-\d{6})$")
CONDITIONS = [
    ("agent", ()), ("single-prompt", ()), ("agent", ("offchain",)), ("agent", ("copytrading",)),
]


def wallets():
    with open(CONFIG, "rb") as f:
        cfg = tomllib.load(f)
    return [(w["name"], w.get("kind", "")) for w in cfg["wallets"] if not w.get("exclude")]


def load_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def runs_of(wallet):
    """Every finished run of the wallet: (mode, hide, stamp, playbook, run)."""
    out = []
    for folder in glob.glob(os.path.join(RESULTS, wallet, "*")):
        m = RUN_DIR.match(os.path.basename(folder))
        playbook = load_json(os.path.join(folder, "playbook.json"))
        if not m or not playbook or m["mode"] == "fake":
            continue
        hide = tuple(h for h in (m["hide"] or "").split("-") if h)
        out.append((m["mode"], hide, m["stamp"], playbook, load_json(os.path.join(folder, "run.json")) or {}))
    return sorted(out, key=lambda r: r[2])


def baseline_of(wallet, hide=()):
    name = "baseline" + ("-" + "-".join(hide) if hide else "") + ".json"
    return load_json(os.path.join(RESULTS, wallet, name))


def pct(x):
    return "—" if x is None else f"{x * 100:.0f}%"


def held_out(r):
    """'2 weeks, 58 buys': the held-out groups and the buys in them, which say how far to trust a score."""
    n, unit = r.get("holdout_groups"), r.get("holdout_unit")
    if not n or not unit:
        return "—"
    buys = r.get("holdout_buys")
    few = " (too few to judge)" if buys is not None and buys < FEW_HELD_OUT else ""
    return f"{n} {unit}{'s' if n != 1 else ''}" + (f", {buys} buys{few}" if buys is not None else "")


def headline(playbook):
    """Held-out precision, recall, unexplained share and the rule count of a playbook."""
    scores = playbook.get("scores") or {}
    held = (scores.get("holdout") or {}).get("playbook") or {}
    return {
        "precision": held.get("precision"), "recall": held.get("recall"), "f1": held.get("f1"),
        "unexplained": held.get("unexplained_buys"), "rules": len(playbook.get("rules") or []),
        "holdout_buys": (scores.get("holdout") or {}).get("buys"), "train_buys": (scores.get("train") or {}).get("buys"),
        "holdout_unit": scores.get("holdout_unit"), "holdout_groups": len(scores.get("holdout_groups") or []),
    }


def row_for(wallet, kind, all_runs=False):
    runs = runs_of(wallet)
    base = baseline_of(wallet)
    row = {"wallet": wallet, "kind": kind}
    if base:
        row.update({
            "rows": sum((base.get("rows") or {}).values()), "buys": sum((base.get("buys") or {}).values()),
            "holdout_unit": base.get("holdout_unit"), "holdout_groups": len(base.get("holdout_groups") or []),
            "holdout_buys": (base.get("buys") or {}).get("holdout"),
            "xgb_picks": (base.get("holdout_scores") or {}).get("picks_bought_coin"),
            "xgb_auc": (base.get("holdout_scores") or {}).get("auc"),
            "xgb_shuffled_picks": (base.get("shuffled_label_test") or {}).get("picks_bought_coin"),
            "set_aside": base.get("moments_set_aside"),
            "set_aside_share": (base.get("moments_set_aside") or 0) / base["moments_in_file"] if base.get("moments_in_file") else None,
        })
    for hide in (("offchain",), ("copytrading",)):
        b = baseline_of(wallet, hide)
        row[f"xgb_picks_no_{hide[0]}"] = (b.get("holdout_scores") or {}).get("picks_bought_coin") if b else None
    for mode, hide in CONDITIONS:
        key = mode if not hide else f"{mode}_no_{hide[0]}"
        got = [(stamp, headline(p), r) for m, h, stamp, p, r in runs if (m, h) == (mode, hide)]
        if not got:
            continue
        # The mean over the condition's runs: the full agent runs more than once, and one run can sit
        # 10+ points from another on the same data.
        def mean(values):
            values = [v for v in values if v is not None]
            return sum(values) / len(values) if values else None
        row[f"{key}_precision"] = mean([h["precision"] for _, h, _ in got])
        row[f"{key}_recall"] = mean([h["recall"] for _, h, _ in got])
        row[f"{key}_unexplained"] = mean([h["unexplained"] for _, h, _ in got])
        row[f"{key}_rules"] = mean([h["rules"] for _, h, _ in got])
        row[f"{key}_cost_usd"] = mean([r.get("cost_usd") for _, _, r in got])
        row[f"{key}_runs"] = len(got)
        row[f"{key}_run"] = got[-1][0]
    repeats = [(stamp, headline(p), r) for mode, hide, stamp, p, r in runs if (mode, hide) == ("agent", ())]
    row["agent_repeats"] = len(repeats)
    if all_runs:
        row["_repeats"] = repeats
    return row


def markdown(rows):
    lines = [
        "# Evaluation: what the rules recover, wallet by wallet",
        "",
        "Every number is on held-out time the agent never saw (a random 20% of the wallet's weeks; days or hours",
        "on short data). *Precision*: of the coins the playbook says the wallet buys, the share it bought.",
        "*Recall*: of the coins it bought, the share the playbook says yes to. *Unexplained*: the share of its buys",
        "no rule covers. XGBoost's number is a different question, the ceiling: given a coin it bought and the",
        "coins it skipped at that moment, how often the model picks the bought one. The shuffled-label test is",
        "the same model on scrambled labels; it should sit near chance (1 in 11, about 9%). *Set aside*: buys of",
        "a coin no skipped coin could resemble (launch not on record, or older than every skipped coin), left out of",
        "training and scoring because any rule would tell them apart by construction. The agent's numbers are",
        "the mean of its runs on the wallet (two each); results/uncertainty.md has each run and 95% ranges.",
        "",
        "## The playbooks against the baselines",
        "",
        "| wallet | kind | buys | set aside | held out | XGBoost picks | shuffled | agent P | R | unexplained | rules | $ | single prompt P | R | unexplained |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append("| {wallet} | {kind} | {buys} | {aside} | {held} | {xgb} | {shuf} | {ap} | {ar} | {au} | {rules} | {cost} | {sp} | {sr} | {su} |".format(
            wallet=r["wallet"], kind=r.get("kind") or "?", buys=r.get("buys") or "—",
            aside=pct(r.get("set_aside_share")),
            held=held_out(r),
            xgb=pct(r.get("xgb_picks")), shuf=pct(r.get("xgb_shuffled_picks")),
            ap=pct(r.get("agent_precision")), ar=pct(r.get("agent_recall")), au=pct(r.get("agent_unexplained")),
            rules=f"{r['agent_rules']:.3g}" if r.get("agent_rules") is not None else "—", cost=f"${r['agent_cost_usd']:.2f}" if r.get("agent_cost_usd") is not None else "—",
            sp=pct(r.get("single-prompt_precision")), sr=pct(r.get("single-prompt_recall")), su=pct(r.get("single-prompt_unexplained")),
        ))
    lines += [
        "",
        "## Ablations: the agent without a group of columns",
        "",
        "Off-chain: the coin's description, image and links. Copy-trading: who bought just before, and the bots",
        "waiting on the coin. XGBoost without the same columns is beside each, so the loss is the data's, not",
        "the agent's.",
        "",
        "| wallet | kind | agent P | R | without off-chain P | R | XGBoost picks | without copy-trading P | R | XGBoost picks |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append("| {wallet} | {kind} | {ap} | {ar} | {op} | {orr} | {ox} | {cp} | {cr} | {cx} |".format(
            wallet=r["wallet"], kind=r.get("kind") or "?",
            ap=pct(r.get("agent_precision")), ar=pct(r.get("agent_recall")),
            op=pct(r.get("agent_no_offchain_precision")), orr=pct(r.get("agent_no_offchain_recall")), ox=pct(r.get("xgb_picks_no_offchain")),
            cp=pct(r.get("agent_no_copytrading_precision")), cr=pct(r.get("agent_no_copytrading_recall")), cx=pct(r.get("xgb_picks_no_copytrading")),
        ))
    by_kind = {}
    for r in rows:
        if r.get("agent_precision") is not None:
            by_kind.setdefault(r.get("kind") or "?", []).append(r)
    if by_kind:
        lines += ["", "## By kind of wallet (means over the wallets with a playbook)", "",
                  "| kind | wallets | XGBoost picks | agent P | R | unexplained | single prompt P | R |", "|---|---|---|---|---|---|---|---|"]
        for kind, rs in sorted(by_kind.items()):
            def mean(key):
                v = [r[key] for r in rs if r.get(key) is not None]
                return sum(v) / len(v) if v else None
            lines.append(f"| {kind} | {len(rs)} | {pct(mean('xgb_picks'))} | {pct(mean('agent_precision'))} | {pct(mean('agent_recall'))} | "
                         f"{pct(mean('agent_unexplained'))} | {pct(mean('single-prompt_precision'))} | {pct(mean('single-prompt_recall'))} |")
    repeats = [(r["wallet"], r["_repeats"]) for r in rows if len(r.get("_repeats") or []) > 1]
    if repeats:
        lines += ["", "## The same agent run again (the spread between runs)", "",
                  "| wallet | run | P | R | unexplained | rules | $ |", "|---|---|---|---|---|---|---|"]
        for wallet, reps in repeats:
            for stamp, h, run in reps:
                lines.append(f"| {wallet} | {stamp} | {pct(h['precision'])} | {pct(h['recall'])} | {pct(h['unexplained'])} | {h['rules']} | "
                             f"{'$%.2f' % run['cost_usd'] if run.get('cost_usd') is not None else '—'} |")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--all-runs", action="store_true", help="also list every repeat of the agent per wallet")
    a = ap.parse_args()
    rows = [row_for(name, kind, all_runs=True) for name, kind in wallets()]
    rows = [r for r in rows if r.get("buys") or r.get("agent_precision") is not None]
    os.makedirs(RESULTS, exist_ok=True)
    md = os.path.join(RESULTS, "evaluation.md")
    with open(md, "w", encoding="utf-8", newline="") as f:
        f.write(markdown(rows if a.all_runs else [{**r, "_repeats": []} for r in rows]))
    fields = sorted({k for r in rows for k in r if not k.startswith("_")}, key=lambda k: (k not in ("wallet", "kind"), k))
    with open(os.path.join(RESULTS, "evaluation.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} wallets -> {md}")
    for r in rows:
        print(f"  {r['wallet']:8} {r.get('kind') or '?':10} XGB {pct(r.get('xgb_picks')):>4}  agent P {pct(r.get('agent_precision')):>4} R {pct(r.get('agent_recall')):>4} "
              f"unexplained {pct(r.get('agent_unexplained')):>4}  single P {pct(r.get('single-prompt_precision')):>4} R {pct(r.get('single-prompt_recall')):>4}  "
              f"-offchain P {pct(r.get('agent_no_offchain_precision')):>4}  -copytrading P {pct(r.get('agent_no_copytrading_precision')):>4}")


if __name__ == "__main__":
    main()
