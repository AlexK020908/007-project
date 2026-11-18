"""How much accuracy the readable playbook gives up against XGBoost, on the same question.

XGBoost's usual score (picks the bought coin among its moment's coins) answers an easier question than a
playbook (buy or not, coin by coin). Here XGBoost answers the playbook's question: trained on the same
training part, it scores every held-out row, and a threshold on its score turns it into yes/no. We read
its precision at the recall the agent's playbook reached (mean of the agent's runs), and its recall at
the agent's precision. Writes results/rules_vs_model.md and .csv.

    python -m study.rules_vs_model [--only name,name]
"""
import argparse, csv, json, os

import numpy as np

from . import baseline, data, evaluate

RESULTS = evaluate.RESULTS


def curve(scores, labels):
    """Precision and recall at every cut of the held-out rows sorted by score, highest first."""
    order = np.argsort(-scores, kind="stable")
    hits = np.cumsum(labels[order])
    k = np.arange(1, len(order) + 1)
    return hits / k, hits / max(1, labels.sum())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = {n for n in a.only.split(",") if n}
    with open(os.path.join(RESULTS, "uncertainty.json"), encoding="utf-8") as f:
        agent = {w["wallet"]: w["conditions"].get("agent") for w in json.load(f)["wallets"]}
    rows = []
    for name, kind in evaluate.wallets():
        if (only and name not in only) or not agent.get(name):
            continue
        print(f"{name}: XGBoost on the playbook's question", flush=True)
        df, train, holdout, _, _ = data.prepare(name)
        X = data.matrix(df, data.feature_columns(df))
        y = df["label"].to_numpy()
        scores = baseline.fit(X[train], y[train]).predict_proba(X[holdout])[:, 1]
        precision, recall = curve(scores, y[holdout])
        p, r = agent[name]["alone"]["precision"], agent[name]["alone"]["recall"]
        # How many coins the playbook says yes to: a playbook saying yes to everything has full recall at
        # chance precision, so this shows the recall is not bought that way.
        held = [pb["scores"]["holdout"] for m, h, _, pb, _ in evaluate.runs_of(name) if (m, h) == ("agent", ())]
        says_yes = float(np.mean([h["playbook"]["says_yes"] for h in held]))
        rows.append({
            "wallet": name, "kind": kind, "agent_precision": p, "agent_recall": r,
            "says_yes_share": says_yes / held[0]["rows"], "yes_per_real_buy": says_yes / max(1, held[0]["buys"]),
            # the best precision XGBoost reaches while finding at least as many buys as the playbook
            "xgb_precision_at_agent_recall": float(precision[recall >= r].max()) if (recall >= r).any() else None,
            # the most buys XGBoost finds while being at least as precise as the playbook
            "xgb_recall_at_agent_precision": float(recall[precision >= p].max()) if (precision >= p).any() else None,
        })
    pct = lambda x: "--" if x is None else f"{x * 100:.0f}%"
    lines = [
        "# The playbook against XGBoost on the same question",
        "",
        "Held-out time. XGBoost scores every row; a threshold makes it say yes or no like a playbook. *XGBoost P at the",
        "agent's R*: its precision when it finds as many of the wallet's buys as the playbook did. *XGBoost R at the",
        "agent's P*: how many buys it finds while being as precise as the playbook. The gap is what readability costs.",
        "*Says yes*: the share of held-out coins the playbook says yes to (the wallet bought about 9%), and yes answers",
        "per real buy (a playbook saying yes to everything would give 11).",
        "",
        "| wallet | kind | agent P | agent R | says yes | yes per real buy | XGBoost P at the agent's R | XGBoost R at the agent's P |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(f"| {r['wallet']} | {r['kind']} | {pct(r['agent_precision'])} | {pct(r['agent_recall'])} | "
                     f"{pct(r['says_yes_share'])} | {r['yes_per_real_buy']:.2f} | "
                     f"{pct(r['xgb_precision_at_agent_recall'])} | {pct(r['xgb_recall_at_agent_precision'])} |")
    for kind in ("bot", "copytrader", "human"):
        rs = [r for r in rows if r["kind"] == kind and r["xgb_precision_at_agent_recall"] is not None]
        if rs:
            m = lambda key: float(np.mean([r[key] for r in rs]))
            lines.append(f"| *mean, {kind}* | ({len(rs)}) | {pct(m('agent_precision'))} | {pct(m('agent_recall'))} | "
                         f"{pct(m('says_yes_share'))} | {m('yes_per_real_buy'):.2f} | "
                         f"{pct(m('xgb_precision_at_agent_recall'))} | {pct(m('xgb_recall_at_agent_precision'))} |")
    with open(os.path.join(RESULTS, "rules_vs_model.md"), "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(RESULTS, "rules_vs_model.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
