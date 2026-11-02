"""Fixed scoring. The agent can't change this file, and held-out scores are computed only here,
after the agent has finished.

A rule says yes or no for each row. For each rule and for the whole playbook (any rule saying yes):
- precision: of the rows it says yes to, the share the wallet bought;
- recall:    of the coins the wallet bought, the share it says yes to;
- unexplained: the share of buys no rule says yes to (1 - recall of the playbook);
- lift:      precision divided by the share of rows bought overall (1 means no better than chance).
"""
import numpy as np


def rule_scores(fired, labels):
    fired = np.asarray([bool(v) for v in fired])
    labels = np.asarray(labels).astype(bool)
    support, hits, positives = int(fired.sum()), int((fired & labels).sum()), int(labels.sum())
    precision = hits / support if support else None
    recall = hits / positives if positives else None
    base = positives / len(labels) if len(labels) else None
    return {
        "says_yes": support,
        "of_which_bought": hits,
        "precision": _r(precision),
        "recall": _r(recall),
        "lift": _r(precision / base) if precision is not None and base else None,
    }


def playbook_scores(fired_by_rule, labels):
    """fired_by_rule: {rule name: yes/no per row}."""
    rules = {name: rule_scores(fired, labels) for name, fired in fired_by_rule.items()}
    if fired_by_rule:
        any_rule = np.any(np.vstack([np.asarray([bool(v) for v in f]) for f in fired_by_rule.values()]), axis=0)
    else:
        any_rule = np.zeros(len(labels), dtype=bool)
    combined = rule_scores(any_rule, labels)
    p, r = combined["precision"], combined["recall"]
    combined["f1"] = _r(2 * p * r / (p + r)) if p and r else 0.0
    combined["unexplained_buys"] = _r(1 - r) if r is not None else None
    return {"rules": rules, "playbook": combined, "rows": len(labels), "buys": int(np.sum(labels))}


def ranking_scores(scores, labels, decision_ids):
    """For a model that scores rows: area under the ROC curve, average precision, and how often
    the bought coin gets the highest score among the coins of its own moment (a k-way tie for the top
    counts as 1/k of a pick, so a model that scores everything alike gets about chance)."""
    from sklearn.metrics import average_precision_score, roc_auc_score

    labels = np.asarray(labels)
    scores = np.asarray(scores, dtype=float)
    out = {"auc": None, "average_precision": None, "picks_bought_coin": None}
    if 0 < labels.sum() < len(labels):
        out["auc"] = _r(roc_auc_score(labels, scores))
        out["average_precision"] = _r(average_precision_score(labels, scores))
    picks, moments = 0, 0
    order = {}
    for i, d in enumerate(decision_ids):
        order.setdefault(d, []).append(i)
    for idx in order.values():
        if len(idx) < 2 or labels[idx].sum() != 1:
            continue
        moments += 1
        s = scores[idx]
        top = np.isclose(s, s.max())
        if labels[idx][top].sum():
            picks += 1 / top.sum()
    out["picks_bought_coin"] = _r(picks / moments) if moments else None
    out["moments"] = moments
    return out


def _r(x):
    return None if x is None else round(float(x), 4)
