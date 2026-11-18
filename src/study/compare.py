"""The agent beside its baselines. Every finished playbook is scored by the same fixed code, two ways
(each coin alone; one pick per moment), on the study's held-out weeks and, with --later, on weeks
collected after the study, which no playbook was written or tuned on.

- busiest coin: no rules at all. Every moment's top coin by one buying column, the column chosen on the
  training weeks. It only answers the one-pick question.
- single prompt: the same model and instructions, 40 example moments, no tools (study.agent --mode
  single-prompt). It writes the same kind of checklist, and the same code sets its thresholds.
- rule learner: study.checklist, learned on the training weeks (no language model).
- agent: its checklist with the thresholds it was submitted with; the mean of its runs.
- XGBoost, for reference, fitted on the training weeks: its precision when it is cut at the agent's
  recall, each coin alone and one pick per moment.

    python -m study.compare [--later <folder>] [--only decu,truno]
    python -m study.compare --rewrite       # the tables again from results/compare.json, nothing rescored

Writes results/compare.md and .json.
"""
import argparse, json, math, os

import numpy as np
import pandas as pd

from . import baseline, checklist, data, evaluate, judge, rescore, scorekeeper

RESULTS = evaluate.RESULTS
WHO = [("busiest", "busiest coin"), ("single", "single prompt"), ("learner", "rule learner"), ("agent", "agent")]
PARTS = [("holdout", "held-out weeks"), ("later", "weeks after the study")]
WAYS = [("alone", "each coin alone"), ("pick", "one pick per moment")]
KINDS = ("bot", "copytrader", "human")
PAIRS = [("agent", "single"), ("agent", "learner"), ("learner", "single")]
MIN_BUYS = 30  # a part with fewer buys is left out of the means and the tests


def table(wallet, later=None, seed=0):
    """(frame, parts): the study's rows with its training and held-out masks, as data.prepare gives them;
    with `later`, that collection's rows too (part "later"), their leader-history counts taken from the
    study's training weeks only and the coins the wallet had already bought in the study left out."""
    study, _, _ = rescore.kept(data.load(data.path_for(wallet)))
    train, holdout, _, _ = data.split(study, seed)
    new = study.iloc[0:0]
    if later and os.path.exists(rescore.table_in(later, wallet)):
        new, _, _ = rescore.kept(data.load(rescore.table_in(later, wallet)))
        new = new[~new["decision_id"].isin(set(study["decision_id"]))].reset_index(drop=True)
    frame = (pd.concat([study, new], ignore_index=True) if len(new) else study).copy()  # one block, so adding columns is fast
    pad = np.zeros(len(new), dtype=bool)
    parts = {"train": np.r_[train, pad], "holdout": np.r_[holdout, pad]}
    if len(new):
        parts["later"] = np.r_[np.zeros(len(study), dtype=bool), ~pad]
    for column, values in data.leader_history(frame, parts["train"]).items():
        frame[column] = values
    return frame, parts


def prf(yes, y):
    hits, n, pos = int((yes & y).sum()), int(yes.sum()), int(y.sum())
    p, r = (hits / n if n else None), (hits / pos if pos else None)
    return {"precision": p, "recall": r, "f1": 2 * p * r / (p + r) if p and r else 0.0}


def keep3(s):
    return {k: s[k] for k in ("precision", "recall", "f1")}


def playbook_scores(frame, parts, y, playbook):
    """A finished playbook as it was submitted, on every part: each coin alone and one pick per moment."""
    fired, _ = judge.fire(frame, parts, (), playbook.get("features"), playbook.get("rules"))
    out = {}
    for part, mask in parts.items():
        alone, pick = judge.answers(frame[mask], fired[part], playbook.get("rules") or [], playbook.get("thresholds"))
        out[part] = {"alone": prf(alone, y[mask]), "pick": prf(pick, y[mask])}
    return out


def learner_scores(frame, parts, y, moments, signs=10, seed=0):
    learned = checklist.learn(checklist.numbers(frame, data.feature_columns(frame)), y, parts["train"], moments, signs, seed)
    score = np.sum([s["shown"] for s in learned], axis=0).astype(float) if learned else np.zeros(len(frame))
    ties, train = checklist.tie_values(frame), parts["train"]
    th = scorekeeper.best_thresholds(score[train], y[train], moments[train], {c: v[train] for c, v in ties.items()})
    out = {}
    for part, mask in parts.items():
        tie = ties[th["tie"]][mask] if th["tie"] else None
        s = scorekeeper.points_scores(score[mask], y[mask], moments[mask], th["buy_at"], th["pick_at"], tie)
        out[part] = {"alone": keep3(s["playbook"]), "pick": keep3(s["one_pick"])}
    return out


def busiest_scores(frame, parts, y, moments):
    """No rules: every moment's top coin by one buying column (checklist.TIES), the column that picks the
    bought coin most often on the training weeks. Returns ({part: {"pick": scores}}, the column)."""
    ties, train = checklist.tie_values(frame), parts["train"]

    def top(column, mask):
        values = np.nan_to_num(ties[column][mask], nan=-1e18)
        return scorekeeper.one_pick(np.ones(int(mask.sum()), dtype=bool), moments[mask], values)

    best = max(ties, key=lambda c: prf(top(c, train), y[train])["f1"])
    return {part: {"alone": None, "pick": prf(top(best, mask), y[mask])} for part, mask in parts.items()}, best


def best_precision_at(hits, total):
    """From the running count of buys among rows sorted best first: a function giving the best precision
    of any cut that reaches a recall."""
    precision, recall = hits / np.arange(1, len(hits) + 1), hits / max(1, total)

    def at(r):
        return float(precision[recall >= r - 1e-9].max()) if r is not None and (recall >= r - 1e-9).any() else None

    return at


def model_scores(frame, parts, y, ids):
    """XGBoost fitted on the training rows: {part: (how often its top coin is the bought one, its one-pick
    precision at a recall, its precision at a recall when every coin is judged alone)}."""
    X = data.matrix(frame, data.feature_columns(frame))
    model = baseline.fit(X[parts["train"]], y[parts["train"]])
    out = {}
    for part, mask in parts.items():
        if part == "train":
            continue
        h = pd.DataFrame({"id": ids[mask], "s": model.predict_proba(X[mask])[:, 1], "y": y[mask]})
        buys = int(y[mask].sum())
        top = h.loc[h.groupby("id")["s"].idxmax()].sort_values("s", ascending=False)
        coins = h.sort_values("s", ascending=False, kind="stable")
        out[part] = (float(top["y"].mean()), best_precision_at(top["y"].cumsum().to_numpy(), buys),
                     best_precision_at(coins["y"].cumsum().to_numpy(), buys))
    return out


def mean_scores(runs):
    """The mean over a condition's runs of {part: {way: {precision, recall, f1}}}."""
    if not runs:
        return None
    out = {}
    for part in runs[0]:
        out[part] = {}
        for way in ("alone", "pick"):
            vals = lambda k: [r[part][way][k] for r in runs if r[part][way][k] is not None]
            out[part][way] = {k: (float(np.mean(vals(k))) if vals(k) else None) for k in ("precision", "recall", "f1")}
    return out


def one_wallet(name, kind, later=None):
    frame, parts = table(name, later)
    y = frame["label"].to_numpy().astype(bool)
    ids = frame["decision_id"].to_numpy()
    moments = pd.factorize(frame["decision_id"])[0]
    runs = [(mode, playbook, run) for mode, hide, _, playbook, run in evaluate.runs_of(name) if not hide]
    scored = lambda mode: mean_scores([playbook_scores(frame, parts, y, pb) for m, pb, _ in runs if m == mode])
    agent = [run for mode, _, run in runs if mode == "agent"]
    busiest, column = busiest_scores(frame, parts, y, moments)
    out = {"wallet": name, "kind": kind, "buys": {p: int(y[m].sum()) for p, m in parts.items()},
           "runs": {"agent": len(agent), "single": sum(mode == "single-prompt" for mode, _, _ in runs)},
           "busiest": busiest, "busiest_column": column,
           "single": scored("single-prompt"),
           "learner": learner_scores(frame, parts, y, moments),
           "agent": scored("agent"),
           "agent_cost": float(np.mean([r.get("cost_usd") or 0 for r in agent])) if agent else None,
           "agent_turns": float(np.mean([r.get("turns") or 0 for r in agent])) if agent else None}
    if "later" in parts:
        t = frame.loc[parts["later"], "t"]
        out["later_from"], out["later_to"] = str(t.min().date()), str(t.max().date())
    out["xgboost"] = {}
    for part, (picks, pick_at, alone_at) in model_scores(frame, parts, y, ids).items():
        ref = out["agent"]
        out["xgboost"][part] = {"picks": picks,
                                "pick_precision_at_recall": pick_at(ref[part]["pick"]["recall"]) if ref else None,
                                "alone_precision_at_recall": alone_at(ref[part]["alone"]["recall"]) if ref else None}
    return out


def counted(results, part, kind=None):
    """The wallets with enough buys in the part to count in its means and tests."""
    return [r for r in results if part in r["buys"] and r["buys"][part] >= MIN_BUYS and kind in (None, r["kind"])]


def mean_of(rows, who, part, way):
    """A system's mean precision, recall and F1 over wallets (None when it does not answer that way)."""
    have = [r[who][part][way] for r in rows if r.get(who) and r[who][part].get(way)]
    if not have:
        return None
    return {k: float(np.mean([h[k] for h in have if h[k] is not None])) for k in ("precision", "recall", "f1")}


def model_mean(rows, part, way):
    x = [r["xgboost"][part].get(f"{way}_precision_at_recall") for r in rows if part in r["xgboost"]]
    x = [v for v in x if v is not None]
    return float(np.mean(x)) if x else None


def against(results, part, way, a, b):
    """The sign test of system a's F1 against system b's, each wallet counting once."""
    gaps = [r[a][part][way]["f1"] - r[b][part][way]["f1"] for r in counted(results, part)
            if r.get(a) and r.get(b) and r[a][part].get(way) and r[b][part].get(way)]
    if not gaps:
        return None
    wins, n = sum(g > 0 for g in gaps), sum(g != 0 for g in gaps)  # a tie counts for neither side
    p = min(1.0, 2 * sum(math.comb(n, i) for i in range(max(wins, n - wins), n + 1)) / 2 ** n) if n else 1.0
    return {"higher": wins, "wallets": len(gaps), "mean_gap": float(np.mean(gaps)), "sign_test_p": p}


def summary(results):
    """The means by kind of wallet and the across-wallet tests, for every part and way."""
    out = {"means": {}, "tests": {}, "wallets": {}}
    for part, _ in PARTS:
        if not counted(results, part):
            continue
        out["wallets"][part] = {kind: len(counted(results, part, kind)) for kind in KINDS}
        for way, _ in WAYS:
            for kind in KINDS:
                rows = counted(results, part, kind)
                if rows:
                    out["means"][f"{part} {way} {kind}"] = {**{who: mean_of(rows, who, part, way) for who, _ in WHO},
                                                             "xgboost": model_mean(rows, part, way)}
            for a, b in PAIRS:
                out["tests"][f"{part} {way} {a} vs {b}"] = against(results, part, way, a, b)
    later = [r for r in results if "later_from" in r]
    if later:
        out["later_from"], out["later_to"] = min(r["later_from"] for r in later), max(r["later_to"] for r in later)
    ran = [r for r in results if r.get("agent")]
    if ran:
        out["agent"] = {"runs": sum(r["runs"]["agent"] for r in ran), "wallets": len(ran),
                        "turns": float(np.mean([r["agent_turns"] for r in ran])), "cost": float(np.mean([r["agent_cost"] for r in ran]))}
    return out


def pct(x):
    return "—" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x * 100:.0f}%"


def cell(s):
    return "—" if not s else f"{pct(s['precision'])} / {pct(s['recall'])} ({pct(s['f1'])})"


def markdown(results, s):
    label = dict(WHO)
    lines = [
        "# The agent beside its baselines",
        "",
        "Precision / recall (F1), every playbook scored by the same fixed code. *Each coin alone*: is this coin one",
        "the wallet buys? *One pick per moment*: of the coins at a moment, which one does it take? *Busiest coin*: no",
        "rules, each moment's top coin by one buying column chosen on the training weeks (it only answers the",
        "one-pick question). The single prompt, the rule learner and the agent all write a point-scored checklist,",
        "and the same code sets their thresholds on the training weeks. Agent numbers are the mean of its runs.",
        "*XGBoost at the same recall*: the model's precision when it is cut where it finds as many buys as the",
        "agent.",
        "",
    ]
    for part, title in PARTS:
        rows = [r for r in results if part in r["buys"]]
        if not rows:
            continue
        note = "random weeks inside the study window that no playbook was written on" if part == "holdout" else \
            f"{s.get('later_from')} to {s.get('later_to')}, collected after the study; no playbook was written or tuned on them"
        for way, heading in WAYS:
            lines += [f"## {title.capitalize()}: {heading}", "", f"{title.capitalize()}: {note}.", "",
                      "| wallet | kind | buys | " + " | ".join(name for _, name in WHO) + " | XGBoost at the same recall |",
                      "|---|---|---|" + "---|" * (len(WHO) + 1)]
            for r in rows:
                few = " (few)" if r["buys"][part] < MIN_BUYS else ""
                lines.append(f"| {r['wallet']} | {r['kind']} | {r['buys'][part]}{few} | "
                             + " | ".join(cell(r[k][part][way] if r.get(k) else None) for k, _ in WHO)
                             + f" | {pct(r['xgboost'][part].get(way + '_precision_at_recall'))} |")
            for kind in KINDS:
                m = s["means"].get(f"{part} {way} {kind}")
                if m:
                    lines.append(f"| *mean, {kind}* | ({s['wallets'][part][kind]}) | | " + " | ".join(cell(m[k]) for k, _ in WHO)
                                 + f" | {pct(m['xgboost'])} |")
            lines.append("")
            for a, b in PAIRS:
                t = s["tests"].get(f"{part} {way} {a} vs {b}")
                if t:
                    lines.append(f"- F1, {label[a]} against the {label[b]}: higher on {t['higher']} of {t['wallets']} wallets, mean gap "
                                 f"{t['mean_gap'] * 100:+.1f} points (sign test p = {t['sign_test_p']:.3f}).")
            lines.append("")
    if "agent" in s:
        lines += [f"The agent: {s['agent']['turns']:.0f} turns and ${s['agent']['cost']:.2f} a run on average "
                  f"({s['agent']['runs']} runs on {s['agent']['wallets']} wallets).", ""]
    return "\n".join(lines) + "\n"


def write(results):
    s = summary(results)
    with open(os.path.join(RESULTS, "compare.json"), "w", encoding="utf-8") as f:
        json.dump({"wallets": results, "summary": s}, f, indent=2)
    text = markdown(results, s)
    with open(os.path.join(RESULTS, "compare.md"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return text


def stored():
    """The wallets of results/compare.json."""
    got = evaluate.load_json(os.path.join(RESULTS, "compare.json"))
    return got["wallets"] if isinstance(got, dict) else got


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--later", help="the folder a later collection wrote to (its TRADER_DATA_DIR)")
    ap.add_argument("--only", default="")
    ap.add_argument("--rewrite", action="store_true", help="write the tables again from results/compare.json")
    a = ap.parse_args()
    if a.rewrite:
        print(write(stored()))
        return
    only = {n for n in a.only.split(",") if n}
    results = []
    for name, kind in evaluate.wallets():
        if only and name not in only:
            continue
        print(name, flush=True)
        results.append(one_wallet(name, kind, a.later))
    print(write(results))


if __name__ == "__main__":
    main()
