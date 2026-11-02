"""XGBoost on every usable column: the accuracy ceiling the agent's readable rules are compared
with, and which columns matter most. Also the leakage test: the same model trained on shuffled
answers must do no better than chance on held-out time, or something in the columns gives the
answer away.

    python -m study.baseline --wallet decu
    python -m study.baseline --wallet decu --hide offchain,copytrading

Writes results/<wallet>/baseline[-hidden groups].json and .md.
"""
import argparse
import json
import os

import numpy as np
import xgboost as xgb

from . import data, scorekeeper
from project_paths import RESULTS_DIR

PARAMS = dict(
    n_estimators=300, max_depth=4, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8,
    enable_categorical=True, tree_method="hist", eval_metric="aucpr", n_jobs=4, random_state=0,
)


def fit(X, y):
    pos = max(1, int(y.sum()))
    model = xgb.XGBClassifier(**PARAMS, scale_pos_weight=(len(y) - pos) / pos)
    model.fit(X, y)
    return model


def run(wallet, hide=(), seed=0):
    df, train, holdout, unit, held = data.prepare(wallet, seed)
    X = data.matrix(df, data.feature_columns(df, hide))
    y = df["label"].to_numpy()

    model = fit(X[train], y[train])
    scores = model.predict_proba(X[holdout])[:, 1]
    result = scorekeeper.ranking_scores(scores, y[holdout], df.loc[holdout, "decision_id"].to_numpy())

    gain = model.get_booster().get_score(importance_type="gain")
    total = sum(gain.values()) or 1
    importance = sorted(((v / total, k) for k, v in gain.items()), reverse=True)[:25]

    shuffled = np.random.default_rng(seed).permutation(y[train])
    leak = scorekeeper.ranking_scores(
        fit(X[train], shuffled).predict_proba(X[holdout])[:, 1], y[holdout], df.loc[holdout, "decision_id"].to_numpy()
    )

    # Single columns that nearly separate bought from skipped on their own deserve a look: they can
    # be a real habit (the coin's age, for a sniper) or a sign the rows were built unevenly.
    from sklearn.metrics import roc_auc_score
    single = []
    for c in X.columns:
        col = X.loc[train, c]
        if str(col.dtype) == "category" or col.notna().sum() < 20:
            continue
        mask = col.notna().to_numpy()
        yy = y[train][mask]
        if 0 < yy.sum() < len(yy):
            auc = roc_auc_score(yy, col.to_numpy()[mask])
            single.append((round(max(auc, 1 - auc), 4), c, "higher" if auc >= 0.5 else "lower"))
    single.sort(reverse=True)

    out = {
        "wallet": wallet,
        "single_columns": [{"column": c, "auc": a, "bought_coins_are": d} for a, c, d in single[:12]],
        "hidden_groups": list(hide),
        "rows": {"train": int(train.sum()), "holdout": int(holdout.sum())},
        "buys": {"train": int(y[train].sum()), "holdout": int(y[holdout].sum())},
        "holdout_unit": unit,
        "holdout_groups": held,
        "columns_used": X.shape[1],
        "holdout_scores": result,
        "shuffled_label_test": leak,
        "top_columns": [{"column": k, "share_of_gain": round(v, 4)} for v, k in importance],
        "moments_set_aside": df.attrs.get("moments_set_aside", 0),
        "moments_in_file": df.attrs.get("moments_in_file"),
        "oldest_skipped_s": df.attrs.get("oldest_skipped_s"),
    }
    folder = os.path.join(RESULTS_DIR, wallet)
    os.makedirs(folder, exist_ok=True)
    stem = "baseline" + ("-" + "-".join(hide) if hide else "")
    with open(os.path.join(folder, stem + ".json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    with open(os.path.join(folder, stem + ".md"), "w", encoding="utf-8") as f:
        f.write(report(out))
    return out


def report(o):
    s, leak = o["holdout_scores"], o["shuffled_label_test"]
    chance = round(o["buys"]["holdout"] / max(1, o["rows"]["holdout"]), 3)  # share of held-out rows bought
    lines = [
        f"# XGBoost baseline: {o['wallet']}" + (f" (hidden: {', '.join(o['hidden_groups'])})" if o["hidden_groups"] else ""),
        "",
        f"Trained on {o['rows']['train']} rows ({o['buys']['train']} buys); scored on {o['rows']['holdout']} held-out rows "
        f"({o['buys']['holdout']} buys) from {len(o['holdout_groups'])} held-out {o['holdout_unit']}s it never saw.",
        "",
        f"Set aside before anything: {o.get('moments_set_aside', 0)} of {o.get('moments_in_file') or '?'} buys whose coin no skipped coin "
        f"could resemble (launch not on record, or older than the oldest skipped coin, {o.get('oldest_skipped_s') or 0:.0f} s).",
        "",
        "| Score on held-out time | Value | What it means |",
        "|---|---|---|",
        f"| Picks the bought coin | {s['picks_bought_coin']} | out of each buy and the coins skipped at that moment, how often the bought one scores highest ({s['moments']} moments) |",
        f"| AUC | {s['auc']} | 0.5 is chance, 1.0 is perfect |",
        f"| Average precision | {s['average_precision']} | chance is about {chance} |",
        "",
        f"**Leakage test:** trained on shuffled answers, the same model gets AUC {leak['auc']} and picks the bought coin "
        f"{leak['picks_bought_coin']} of the time. It should not be clearly above 0.5. Below 0.5 is normal when the real "
        "signal is strong: most shuffled \"buys\" are really skipped coins, so the model learns what skipped coins look like.",
        "",
        "## Single columns that separate bought from skipped on their own",
        "",
        "AUC of each column alone on the training rows. Above about 0.95 deserves a look: it can be a real habit, or a sign "
        "the rows were built unevenly (for example, skipped coins drawn from older launches than the bought ones).",
        "",
        "| Column | AUC alone | Bought coins have it |",
        "|---|---|---|",
        *[f"| {c['column']} | {c['auc']} | {c['bought_coins_are']} |" for c in o["single_columns"]],
        "",
        "## Columns that matter most",
        "",
        "| Column | Share of the model's gain |",
        "|---|---|",
    ]
    lines += [f"| {c['column']} | {c['share_of_gain']} |" for c in o["top_columns"]]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--wallet", required=True)
    parser.add_argument("--hide", default="", help="comma-separated column groups to hide: " + ", ".join(data.GROUPS))
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    hide = tuple(h for h in args.hide.split(",") if h)
    out = run(args.wallet, hide, args.seed)
    print(report(out))


if __name__ == "__main__":
    main()
