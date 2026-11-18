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


# Point-scored playbooks (the agent's checklists): each sign a coin shows adds its points to the coin's score.

def one_pick(yes, moments, score, tie=None):
    """Of each moment's rows marked yes, the one with the highest score; ties go to the higher `tie`
    value, and rows still tied are all kept. `moments` are whole numbers, one per moment."""
    yes, moments = np.asarray(yes, dtype=bool), np.asarray(moments)
    if not len(yes):
        return yes
    n = int(moments.max()) + 1

    def top_of(values):
        v = np.where(keep, values, -np.inf)
        best = np.full(n, -np.inf)
        np.maximum.at(best, moments, v)
        return keep & (v == best[moments])

    keep = yes
    keep = top_of(np.asarray(score, dtype=float))
    if tie is not None:
        keep = top_of(np.nan_to_num(np.asarray(tie, dtype=float), nan=-1e18))
    return keep


def points_scores(score, labels, moments, buy_at, pick_at, tie=None):
    """A point-scored playbook, scored two ways. Each coin alone: yes when its score reaches `buy_at`.
    One pick per moment: the top-scoring coin of the moment, when it reaches `pick_at`."""
    score, labels = np.asarray(score, dtype=float), np.asarray(labels).astype(bool)

    def with_f1(yes):
        s = rule_scores(yes, labels)
        p, r = s["precision"], s["recall"]
        s["f1"] = _r(2 * p * r / (p + r)) if p and r else 0.0
        s["unexplained_buys"] = _r(1 - r) if r is not None else None
        return s

    return {"playbook": with_f1(score >= buy_at),
            "one_pick": with_f1(one_pick(score >= pick_at, moments, score, tie)),
            "rows": len(labels), "buys": int(labels.sum())}


def best_thresholds(score, labels, moments, ties=None):
    """The two thresholds of a point-scored playbook, chosen on the rows given (training rows only):
    `buy_at`, the score from which a coin judged alone is a yes (best F1); `pick_at`, the lowest score at
    which the moment's top coin is taken, with the tie-breaking column (best F1 of the one pick).
    `ties`: {column name: values} to choose the tie-break from, or None for no tie-break."""
    score, labels = np.asarray(score, dtype=float), np.asarray(labels).astype(bool)
    levels = sorted(set(score[score > 0].tolist())) or [1.0]

    def f1(yes):
        hits = (yes & labels).sum()
        return 2 * hits / (yes.sum() + labels.sum()) if hits else 0.0

    buy_at = max(levels, key=lambda m: (f1(score >= m), -m))
    options = list((ties or {None: None}).items())
    pick_at, tie = max(((m, name) for m in levels for name, _ in options),
                       key=lambda mt: (f1(one_pick(score >= mt[0], moments, score, dict(options)[mt[1]])), -mt[0]))
    return {"buy_at": float(buy_at), "pick_at": float(pick_at), "tie": tie}
