"""Is the XGBoost baseline a fair ceiling? Two checks on the held-out weeks. Neither is used to choose
anything in the study (that would be tuning on the test weeks); they only say how far the baseline moves.

1. Settings: the study's fixed settings against a shallower, a deeper and a larger model, and a ranking
   objective that learns the order of the coins inside a moment. People only: the bots are at 99-100%.
2. Columns it never saw. XGBoost gets numbers, yes/no columns and short lists of labels; names, addresses,
   links and the launch tool (over 50 values) are left out (data.matrix). Here it also gets the launch
   tool and the quote token as categories (the 30 and 10 most common in the training weeks), and the
   features the agent wrote for the wallet. Mean of three seeds.

    python -m study.model_check [--only decu,truno]

Writes results/model_check.md and .json. About ten minutes.
"""
import argparse, json, os

import numpy as np
import pandas as pd
import xgboost as xgb

from . import baseline, data, evaluate, sandbox, scorekeeper
from .rules_vs_model import curve

RESULTS = evaluate.RESULTS
SETTINGS = {
    "the study's (300 trees, depth 4)": {},
    "shallower (600 trees, depth 3)": dict(n_estimators=600, max_depth=3),
    "deeper (800 trees, depth 6)": dict(n_estimators=800, max_depth=6, learning_rate=0.03, min_child_weight=5),
    "larger (1,500 trees, depth 5)": dict(n_estimators=1500, max_depth=5, learning_rate=0.02, min_child_weight=3),
}
RANKER = "ranking objective (pairwise, 300 trees, depth 4)"
COLUMNS = ["the study's columns", "+ launch tool and quote token", "+ the agent's features", "+ both"]
SEEDS = (0, 1, 2)


def precision_at(scores, labels, recall):
    """Precision when the rows are cut, highest score first, where recall reaches `recall`."""
    if recall is None:
        return None
    precision, got = curve(np.asarray(scores), np.asarray(labels))
    return float(precision[min(int(np.searchsorted(got, recall - 1e-9)), len(precision) - 1)])


def scored(s, y, ids, recall):
    r = scorekeeper.ranking_scores(s, y, ids)
    return {"picks": r["picks_bought_coin"], "precision_at_agent_recall": precision_at(s, y, recall)}


def classifier(X, y, train, **changes):
    pos = max(1, int(y[train].sum()))
    return xgb.XGBClassifier(**{**baseline.PARAMS, **changes}, scale_pos_weight=(train.sum() - pos) / pos).fit(X[train], y[train])


def ranker(X, y, ids, train):
    order = np.argsort(ids[train], kind="stable")  # a ranker wants each moment's rows together
    _, groups = np.unique(ids[train][order], return_inverse=True)
    params = {k: v for k, v in baseline.PARAMS.items() if k != "eval_metric"}
    return xgb.XGBRanker(**params, objective="rank:pairwise").fit(X[train].iloc[order], y[train][order], qid=groups)


def most_common(series, train, k):
    """A text column as a category: its k most common values in the training weeks, the rest as one."""
    s = series.astype(object).where(series.notna(), "(none)")
    keep = s[train].value_counts().head(k).index
    return s.where(s.isin(keep), "(other)").astype("category")


def agent_features(df, playbook):
    """The features of a playbook computed on every row, as the judge computes them."""
    frame = df[data.feature_columns(df)].copy()
    names = []
    for f in playbook.get("features") or []:
        reads = sandbox.columns_read(f["code"], "feature")
        cols = [c for c in (reads if reads is not None else frame.columns) if c in frame.columns]
        values, _ = sandbox.run(f["code"], "feature", data.records(frame, cols))
        if values is not None and len(values) == len(frame):
            frame[f["name"]] = pd.Series(values, dtype=object).to_numpy()
            names.append(f["name"])
    return data.matrix(frame, names)


def mean_of(results):
    keys = results[0].keys()
    return {k: (float(np.mean([r[k] for r in results])) if all(r[k] is not None for r in results) else None) for k in keys}


def one_wallet(name, kind):
    df, train, holdout, _, _ = data.prepare(name, 0)
    y, ids = df["label"].to_numpy(), df["decision_id"].to_numpy()
    recall = evaluate.row_for(name, kind).get("agent_recall")
    X = data.matrix(df, data.feature_columns(df))
    held = lambda model, Xv, how="proba": scored(model.predict_proba(Xv[holdout])[:, 1] if how == "proba" else model.predict(Xv[holdout]),
                                                 y[holdout], ids[holdout], recall)
    out = {"wallet": name, "kind": kind, "columns_given": int(X.shape[1]), "settings": {}, "columns": {}}
    if kind == "human":
        for label, changes in SETTINGS.items():
            out["settings"][label] = held(classifier(X, y, train, **changes), X)
        out["settings"][RANKER] = held(ranker(X, y, ids, train), X, "rank")
    extra = pd.DataFrame({"launch_tool": most_common(df["coin_launch_host"], train, 30),
                          "quote_token": most_common(df["coin_quote"], train, 10)}, index=df.index)
    first = [p for mode, hide, _, p, _ in evaluate.runs_of(name) if mode == "agent" and not hide]
    written = agent_features(df, first[-1]) if first else pd.DataFrame(index=df.index)
    variants = dict(zip(COLUMNS, (X, pd.concat([X, extra], axis=1), pd.concat([X, written], axis=1), pd.concat([X, extra, written], axis=1))))
    for label, Xv in variants.items():
        out["columns"][label] = mean_of([held(classifier(Xv, y, train, random_state=seed), Xv) for seed in SEEDS])
    out["agent_features"] = list(written.columns)
    return out


def pct(x):
    return "—" if x is None else f"{x * 100:.1f}%"


def markdown(results):
    people = [r for r in results if r["kind"] == "human"]
    bots = [r for r in results if r["kind"] != "human"]
    lines = [
        "# Is the XGBoost baseline a fair ceiling?",
        "",
        "Held-out weeks. *Picks*: how often the model ranks the bought coin first among the coins of its moment.",
        "*Precision at the agent's recall*: the model made to say yes or no per coin, cut where it finds as many",
        "buys as the agent's playbook, each coin judged alone. Nothing here was used to choose the study's settings.",
        "",
        f"XGBoost is given {min(r['columns_given'] for r in results)}–{max(r['columns_given'] for r in results)} columns: numbers, yes/no columns and short "
        "lists of labels. Left out: names, addresses, links",
        "and the launch tool (free text or over 50 values; `data.matrix`).",
        "",
    ]
    if people:
        lines += ["## 1. Other settings (people, mean of " + str(len(people)) + " wallets)", "",
                  "| Settings | Picks | Precision at the agent's recall |", "|---|---|---|"]
        for label in list(SETTINGS) + [RANKER]:
            m = mean_of([r["settings"][label] for r in people])
            lines.append(f"| {label} | {pct(m['picks'])} | {pct(m['precision_at_agent_recall'])} |")
        lines.append("")
    lines += ["## 2. Columns it never saw (mean of three seeds)", ""]
    for title, group in (("People", people), ("Bots and copy bots", bots)):
        if not group:
            continue
        lines += [f"**{title}** ({len(group)} wallets)", "", "| Columns | Picks | Precision at the agent's recall |", "|---|---|---|"]
        for label in COLUMNS:
            m = mean_of([r["columns"][label] for r in group])
            lines.append(f"| {label} | {pct(m['picks'])} | {pct(m['precision_at_agent_recall'])} |")
        lines.append("")
    lines += ["## Per wallet: picks with the study's columns → with the launch tool, quote token and the agent's features", ""]
    lines += [f"- {r['wallet']} ({r['kind']}): {pct(r['columns'][COLUMNS[0]]['picks'])} → {pct(r['columns'][COLUMNS[3]]['picks'])}"
              + (f"; the agent's features: {', '.join(r['agent_features'])}" if r["agent_features"] else "") for r in results]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = {n for n in a.only.split(",") if n}
    results = []
    for name, kind in evaluate.wallets():
        if only and name not in only:
            continue
        print(name, flush=True)
        results.append(one_wallet(name, kind))
    with open(os.path.join(RESULTS, "model_check.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    text = markdown(results)
    with open(os.path.join(RESULTS, "model_check.md"), "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
