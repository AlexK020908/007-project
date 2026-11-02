"""Scores a finished playbook on held-out time. Fixed code: runs only after the agent is done,
in a different process from the agent's tools, and its numbers are never shown to the agent.

The agent's own features are recomputed from their saved code on every row first, so rules that use
them work on held-out rows too.
"""
import pandas as pd

from . import data, sandbox, scorekeeper


def judge(wallet, hide, seed, features, rules):
    df, train, holdout, unit, held = data.prepare(wallet, seed)
    labels = df["label"].to_numpy()
    parts = {"train": train, "holdout": holdout}
    fired, problems = fire(df, parts, hide, features, rules)
    out = {"holdout_unit": unit, "holdout_groups": held}
    for part, mask in parts.items():
        out[part] = scorekeeper.playbook_scores(fired[part], labels[mask])
    out["problems"] = problems
    return out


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
