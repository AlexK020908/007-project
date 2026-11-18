"""Would translating XGBoost into a playbook-sized set of rules beat the agent's rules?

On each human wallet, a small decision tree (8 or 16 leaves: about as many conditions as a playbook)
is fit to XGBoost's own scores on the training part (distillation), and another to the real labels.
Each is scored on held-out time by its precision at the agent's recall (mean of the agent's runs),
like study.rules_vs_model. Writes results/distill_test.md.

    python -m study.distill_test [--only decu,truno]
"""
import argparse, json, os

import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

from . import baseline, data, evaluate
from .rules_vs_model import curve

RESULTS = evaluate.RESULTS


def numeric(X):
    """Category columns as codes: sklearn's trees take numbers only."""
    X = X.copy()
    for c in X.columns:
        if str(X[c].dtype) == "category":
            X[c] = X[c].cat.codes.replace(-1, np.nan)
    return X.astype(float)


def precision_at(scores, labels, recall_wanted):
    precision, recall = curve(scores, labels)
    ok = recall >= recall_wanted
    return float(precision[ok].max()) if ok.any() else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = {n for n in a.only.split(",") if n}
    with open(os.path.join(RESULTS, "uncertainty.json"), encoding="utf-8") as f:
        agent = {w["wallet"]: w["conditions"].get("agent") for w in json.load(f)["wallets"]}
    rows = []
    for name, kind in evaluate.wallets():
        if kind != "human" or (only and name not in only) or not agent.get(name):
            continue
        df, train, holdout, _, _ = data.prepare(name)
        X = numeric(data.matrix(df, data.feature_columns(df)))
        y = df["label"].to_numpy()
        r = agent[name]["alone"]["recall"]
        model = baseline.fit(X[train], y[train])
        teacher = model.predict_proba(X[train])[:, 1]
        row = {"wallet": name, "agent playbook": agent[name]["alone"]["precision"],
               "XGBoost": precision_at(model.predict_proba(X[holdout])[:, 1], y[holdout], r)}
        for leaves in (8, 16):
            tree = DecisionTreeRegressor(max_leaf_nodes=leaves, min_samples_leaf=50, random_state=0).fit(X[train], teacher)
            row[f"XGBoost as {leaves} rules"] = precision_at(tree.predict(X[holdout]), y[holdout], r)
        tree = DecisionTreeClassifier(max_leaf_nodes=16, min_samples_leaf=50, random_state=0, class_weight="balanced")
        row["16 rules learned from the trades"] = precision_at(tree.fit(X[train], y[train]).predict_proba(X[holdout])[:, 1], y[holdout], r)
        rows.append(row)
        print(name, {k: round(v, 3) for k, v in row.items() if k != "wallet"}, flush=True)
    t = pd.DataFrame(rows).set_index("wallet")
    t.loc["mean"] = t.mean()
    with open(os.path.join(RESULTS, "distill_test.md"), "w", encoding="utf-8", newline="") as f:
        f.write("# A playbook-sized translation of XGBoost against the agent's playbook\n\n"
                "Precision on held-out time at the agent's recall, human wallets, percent.\n\n")
        f.write((t * 100).round(0).to_markdown() + "\n")
    print((t * 100).round(0).to_string())


if __name__ == "__main__":
    main()
