"""Scores a finished playbook on held-out time. Fixed code: runs only after the agent is done,
in a different process from the agent's tools, and its numbers are never shown to the agent.

The agent's own features are recomputed from their saved code on every row first, so rules that use
them work on held-out rows too.
"""
import numpy as np
import pandas as pd

from . import data, sandbox, scorekeeper


def judge(wallet, hide, seed, features, rules, thresholds=None):
    """thresholds: the playbook's {buy_at, pick_at, tie}, set on training rows when it was submitted. Its
    `playbook` scores are each coin judged alone (a score of buy_at or more), with `one_pick` beside them:
    the top-scoring coin of each moment. Without thresholds (the earlier form: yes/no rules) the `playbook`
    scores are any rule saying yes."""
    df, train, holdout, unit, held = data.prepare(wallet, seed)
    labels = df["label"].to_numpy()
    parts = {"train": train, "holdout": holdout}
    fired, problems = fire(df, parts, hide, features, rules)
    out = {"holdout_unit": unit, "holdout_groups": held}
    for part, mask in parts.items():
        out[part] = scorekeeper.playbook_scores(fired[part], labels[mask])
        if thresholds:
            out[part].update(points(df[mask], fired[part], rules, thresholds))
    out["problems"] = problems
    return out


def score_of(sub, fired, rules, thresholds):
    """A point-scored playbook on the rows `sub`, given which rows show each sign: (each coin's score, the
    moment each row belongs to, the tie-break column's values or None)."""
    shown = [r.get("points", 1) * np.asarray([bool(v) for v in fired[r["name"]]]) for r in rules]
    score = np.sum(shown, axis=0).astype(float) if shown else np.zeros(len(sub))
    tie = thresholds.get("tie")
    return score, pd.factorize(sub["decision_id"])[0], pd.to_numeric(sub[tie], errors="coerce").to_numpy() if tie else None


def points(sub, fired, rules, thresholds):
    """The scores of a point-scored playbook on the rows `sub`: each coin alone and one pick per moment
    (scorekeeper.points_scores)."""
    score, moments, tie = score_of(sub, fired, rules, thresholds)
    s = scorekeeper.points_scores(score, sub["label"].to_numpy(), moments, thresholds["buy_at"], thresholds["pick_at"], tie)
    return {"playbook": s["playbook"], "one_pick": s["one_pick"]}


def answers(sub, fired, rules, thresholds=None):
    """The rows of `sub` a playbook says yes to, as (each coin alone, one pick per moment). Without
    thresholds (a playbook of yes/no rules) a coin is a yes when any rule fires, both ways."""
    if not thresholds:
        yes = [np.asarray([bool(v) for v in f]) for f in fired.values()]
        any_rule = np.any(np.vstack(yes), axis=0) if yes else np.zeros(len(sub), dtype=bool)
        return any_rule, any_rule
    score, moments, tie = score_of(sub, fired, rules, thresholds)
    return score >= thresholds["buy_at"], scorekeeper.one_pick(score >= thresholds["pick_at"], moments, score, tie)


def fire(df, parts, hide, features, rules):
    """({part: {rule name: yes/no per row of df[mask]}}, problems) for parts {name: row mask}: the
    agent's features recomputed from their saved code on every row (as the agent's tools ran them),
    then each rule run on each part's rows."""
    columns = data.feature_columns(df, hide)
    frame = df[columns].copy()
    problems = {}

    def rows_for(code, func, part):
        """Only the columns the code reads, like the agent's tools."""
        reads = sandbox.columns_read(code, func)
        cols = [c for c in (reads if reads is not None else frame.columns) if c in frame.columns]
        return data.records(part, cols)

    for f in features or []:
        values, problem = sandbox.run(f["code"], "feature", rows_for(f["code"], "feature", frame))
        if values is not None and len(values) != len(frame):
            values, problem = None, f"got {len(values)} values for {len(frame)} rows"
        if problem:
            problems[f"feature {f['name']}"] = problem
        frame[f["name"]] = pd.Series(values if values is not None else [None] * len(frame), dtype=object).to_numpy()
    fired = {}
    for part, mask in parts.items():
        sub = frame[mask]
        fired[part] = {}
        for r in rules or []:
            values, problem = sandbox.run(r["code"], "rule", rows_for(r["code"], "rule", sub))
            if values is not None and len(values) != len(sub):
                values, problem = None, f"got {len(values)} values for {len(sub)} rows"
            if problem:
                problems[f"rule {r['name']} ({part})"] = problem
            fired[part][r["name"]] = values if values is not None else [False] * len(sub)
    return fired, problems
