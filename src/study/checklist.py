"""A checklist learned without a language model: 'a coin showing at least m of these n signs'.

One candidate sign per column: the cut, at a round value near a quantile of the training rows, that best
separates bought from skipped coins. Signs are then added one at a time, each the one that makes the count
of signs shown rank the training rows best (average precision). Fixed code sets the two thresholds
(scorekeeper.best_thresholds). Readable by construction, and it uses nothing but the columns as given.

It serves twice: as the agent's starting point (its suggest_checklist tool) and as a baseline for the
agent, a rule learner on the same data.

    python -m study.checklist [--only decu,truno] [--signs 10]

Writes results/checklist.md and .json: per wallet, the signs and their held-out scores, each coin alone
and one pick per moment.
"""
import argparse, json, os

import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score

from . import data, evaluate, scorekeeper

RESULTS = evaluate.RESULTS
# Columns the pick may break ties with: how much buying a coin has, in plain terms.
TIES = ["tape_buys_5s", "tape_sol_in_5s", "tape_buys_30s", "tape_sol_in_30s", "tape_buyers_30s", "holders",
        "tape_curve_progress", "tape_mcap_sol", "tape_largest_buy_sol", "tape_change_30s", "tape_trades"]
SELECT_ROWS = 40000  # signs are chosen on at most this many training rows (whole moments), for speed


def numbers(frame, columns):
    """The columns that are numbers or true/false, as floats (text and labelled categories are left out)."""
    X = data.matrix(frame, columns)
    return X[[c for c in X.columns if str(X[c].dtype) != "category"]].astype(float)


def round_cut(q):
    """A threshold a person would write: two significant digits."""
    return float(f"{q:.2g}")


def candidates(X, y, rows):
    """One sign per column: {column, op, value} and whether each row shows it. The cut is the rounded
    training quantile, in either direction, with the largest (share of buys) - (share of skipped)."""
    out = []
    pos, neg = y & rows, ~y & rows
    for c in X.columns:
        v = X[c].to_numpy()
        if np.isnan(v[rows]).all():
            continue
        best = None
        for q in sorted({round_cut(q) for q in np.nanquantile(v[rows], np.linspace(0.05, 0.95, 19))}):
            for op, shown in ((">=", v >= q), ("<", v < q)):
                gap = shown[pos].mean() - shown[neg].mean()
                if best is None or gap > best[0]:
                    best = (gap, op, q, shown)
        if best and best[0] > 0.05:
            out.append({"column": c, "op": best[1], "value": best[2], "shown": best[3],
                        "share_of_buys": float(best[3][pos].mean()), "share_of_skipped": float(best[3][neg].mean())})
    return out


def learn(X, y, rows, moments, n=10, seed=0):
    """Up to n signs, chosen greedily on `rows`. Returns the signs (each with `shown` over every row)."""
    cand = candidates(X, y, rows)
    if not cand:
        return []
    select = rows
    if rows.sum() > SELECT_ROWS:  # whole moments, so a moment's coins stay together
        ids = np.unique(moments[rows])
        keep = np.random.default_rng(seed).choice(ids, size=int(len(ids) * SELECT_ROWS / rows.sum()), replace=False)
        select = rows & np.isin(moments, keep)
    B = np.column_stack([c["shown"] for c in cand]).astype(np.int8)
    chosen, count, last = [], np.zeros(len(y), dtype=np.int16), 0.0
    for _ in range(min(n, len(cand))):
        scored = [(average_precision_score(y[select], (count + B[:, j])[select]), j) for j in range(len(cand)) if j not in chosen]
        ap, j = max(scored)
        if ap <= last + 1e-4:  # nothing left that helps
            break
        chosen.append(j); count = count + B[:, j]; last = ap
    return [cand[j] for j in chosen]


def as_rule(sign):
    """A learned sign as a rule the agent's tools and the judge can run."""
    c, op, v = sign["column"], sign["op"], sign["value"]
    return {"name": f"{c}_{'ge' if op == '>=' else 'lt'}_{str(v).replace('.', 'p').replace('-', 'm')}",
            "description": f"{c} {op} {v:g}",
            "code": f"def rule(row):\n    v = row.get('{c}')\n    return v is not None and v {op} {v!r}",
            "points": 1}


def tie_values(frame, columns=None):
    """{column: values} for the tie-break choice, from the columns the frame has."""
    return {c: pd.to_numeric(frame[c], errors="coerce").to_numpy() for c in (columns or TIES) if c in frame.columns}


def run(wallet, n=10, seed=0):
    df, train, holdout, unit, held = data.prepare(wallet, seed)
    y = df["label"].to_numpy().astype(bool)
    moments = pd.factorize(df["decision_id"])[0]
    X = numbers(df, data.feature_columns(df))
    signs = learn(X, y, train, moments, n, seed)
    score = np.sum([s["shown"] for s in signs], axis=0).astype(float) if signs else np.zeros(len(df))
    ties = tie_values(df)
    th = scorekeeper.best_thresholds(score[train], y[train], moments[train], {c: v[train] for c, v in ties.items()})
    tie = ties.get(th["tie"])
    out = {"wallet": wallet, "signs": [{k: v for k, v in s.items() if k != "shown"} for s in signs], "thresholds": th,
           "holdout_unit": unit, "holdout_groups": held}
    for part, mask in (("train", train), ("holdout", holdout)):
        out[part] = scorekeeper.points_scores(score[mask], y[mask], moments[mask], th["buy_at"], th["pick_at"],
                                              None if tie is None else tie[mask])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="")
    ap.add_argument("--signs", type=int, default=10)
    a = ap.parse_args()
    only = {n for n in a.only.split(",") if n}
    pct = lambda x: "—" if x is None else f"{x * 100:.0f}%"
    results, lines = [], [
        "# A checklist learned without a language model",
        "",
        f"Up to {a.signs} single-column signs per wallet, chosen greedily on the training weeks; a coin's score is the",
        "number of signs it shows. Held-out weeks. *Each coin alone*: yes when the score reaches the first threshold.",
        "*One pick*: the top-scoring coin of each moment, when it reaches the second (ties: the column named).",
        "",
        "| wallet | kind | signs | each coin alone P / R (F1) | one pick P / R (F1) | thresholds | tie |",
        "|---|---|---|---|---|---|---|",
    ]
    for name, kind in evaluate.wallets():
        if only and name not in only:
            continue
        r = run(name, a.signs)
        r["kind"] = kind
        results.append(r)
        p, o, th = r["holdout"]["playbook"], r["holdout"]["one_pick"], r["thresholds"]
        lines.append(f"| {name} | {kind} | {len(r['signs'])} | {pct(p['precision'])} / {pct(p['recall'])} ({pct(p['f1'])}) | "
                     f"{pct(o['precision'])} / {pct(o['recall'])} ({pct(o['f1'])}) | {th['buy_at']:g}+ alone, {th['pick_at']:g}+ to pick | {th['tie']} |")
        print(lines[-1], flush=True)
    for kind in ("bot", "copytrader", "human"):
        g = [r for r in results if r["kind"] == kind]
        if g:
            m = lambda part, k: float(np.mean([r["holdout"][part][k] or 0 for r in g]))
            lines.append(f"| *mean, {kind}* | ({len(g)}) | | {pct(m('playbook', 'precision'))} / {pct(m('playbook', 'recall'))} ({pct(m('playbook', 'f1'))}) | "
                         f"{pct(m('one_pick', 'precision'))} / {pct(m('one_pick', 'recall'))} ({pct(m('one_pick', 'f1'))}) | | |")
            print(lines[-1], flush=True)
    lines += ["", "## The signs", ""]
    for r in results:
        lines.append(f"**{r['wallet']}**: " + "; ".join(f"{s['column']} {s['op']} {s['value']:g} ({pct(s['share_of_buys'])} of buys, "
                                                        f"{pct(s['share_of_skipped'])} of skipped)" for s in r["signs"]))
        lines.append("")
    with open(os.path.join(RESULTS, "checklist.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    with open(os.path.join(RESULTS, "checklist.md"), "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
