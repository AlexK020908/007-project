"""Free ways to sharpen a finished playbook, without another agent run.

A wallet buys one coin at each moment, but a playbook can say yes to several of the moment's coins, and at
most one of them is right. *One pick*: when several match, keep the coin the playbook's strongest rule
says yes to (the rule most precise on training time), then, if still tied, the one with the most buying
by a column chosen on training time (TIEBREAKS). Two other variants: *drop weak rules* (rules under a
training-precision floor chosen on training time) and *both runs agree* (yes only where both of the
agent's runs say yes). Everything is chosen on training time and scored on held-out time, for each of the
agent's runs (means shown).

For comparison, on the same held-out moments: the *hottest coin* alone (no rules: each moment's top coin
by one column chosen on training time) and XGBoost answering the one-pick question (its top coin per
moment, keeping the moments where its top score is highest) at the one-pick playbook's recall.
Writes results/playbook_variants.md and .csv.

    python -m study.playbook_variants [--only name,name]
"""
import argparse, csv, os

import numpy as np
import pandas as pd

from . import baseline, data, evaluate, judge

RESULTS = evaluate.RESULTS
# readable "most buying" columns a tie-break may use
TIEBREAKS = ["tape_buys_5s", "tape_sol_in_5s", "tape_buys_30s", "tape_sol_in_30s", "tape_buyers_30s", "holders",
             "tape_curve_progress", "tape_mcap_sol", "tape_largest_buy_sol", "tape_change_30s", "tape_trades"]


def precision_recall(yes, labels):
    hits = int((yes & labels).sum())
    return (hits / yes.sum() if yes.sum() else None), hits / max(1, labels.sum())


def f1(p, r):
    return 2 * p * r / (p + r) if p and r else 0.0


def one_pick(yes, ids, key):
    """Of each moment's yes rows, those with the highest key (all of them if tied); empty keys rank last."""
    k = pd.Series(np.where(yes, np.nan_to_num(np.asarray(key, dtype=float), nan=-1e18), -np.inf))
    return yes & (k == k.groupby(ids).transform("max")).to_numpy()


def any_yes(fired, n):
    return np.any(np.vstack(list(fired.values())), axis=0) if fired else np.zeros(n, dtype=bool)


def variants(df, parts, ids, y, playbook):
    """{variant: {part: yes per row}} for one run's playbook."""
    fired, _ = judge.fire(df, parts, (), playbook.get("features"), playbook.get("rules"))
    fired = {part: {r: np.asarray([bool(v) for v in vals]) for r, vals in f.items()} for part, f in fired.items()}
    train = parts["train"]
    yes = {part: any_yes(f, parts[part].sum()) for part, f in fired.items()}
    rule_p = {r: precision_recall(v, y[train])[0] or 0.0 for r, v in fired["train"].items()}

    def strongest(part):
        """For each row, the training precision of the most precise rule saying yes to it."""
        f = fired[part]
        return np.max(np.vstack([np.where(v, rule_p[r], 0.0) for r, v in f.items()]), axis=0) if f else np.zeros(parts[part].sum())

    def picked(part, column):
        first = one_pick(yes[part], ids[parts[part]], strongest(part))
        return one_pick(first, ids[parts[part]], df.loc[parts[part], column].to_numpy())

    columns = [c for c in TIEBREAKS if c in df.columns]
    tiebreak = max(columns, key=lambda c: f1(*precision_recall(picked("train", c), y[train])))

    def kept(part, floor):
        keep = {r: v for r, v in fired[part].items() if rule_p[r] >= floor}
        return any_yes(keep, parts[part].sum())

    floor = max(sorted({0.0, *rule_p.values()}), key=lambda fl: f1(*precision_recall(kept("train", fl), y[train])))
    return {"as is": yes, "one pick": {p: picked(p, tiebreak) for p in parts},
            "drop weak rules": {p: kept(p, floor) for p in parts}}, tiebreak


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    only = {n for n in a.only.split(",") if n}
    rows = []
    for name, kind in evaluate.wallets():
        playbooks = [pb for m, h, _, pb, _ in evaluate.runs_of(name) if (m, h) == ("agent", ())]
        if (only and name not in only) or not playbooks:
            continue
        print(f"{name}: {len(playbooks)} runs", flush=True)
        df, train, holdout, _, _ = data.prepare(name)
        y = df["label"].to_numpy().astype(bool)
        ids = df["decision_id"].to_numpy()
        parts = {"train": train, "holdout": holdout}
        held_y, held_ids = y[holdout], ids[holdout]
        scores, held_yes, tiebreaks = {}, [], []
        for pb in playbooks:
            v, tiebreak = variants(df, parts, ids, y, pb)
            tiebreaks.append(tiebreak)
            held_yes.append(v["as is"]["holdout"])
            for variant, yes in v.items():
                scores.setdefault(variant, []).append(precision_recall(yes["holdout"], held_y))
        if len(held_yes) >= 2:
            scores["both runs agree"] = [precision_recall(np.logical_and.reduce(held_yes), held_y)]
        # the hottest coin alone: each moment's top coin by one column, chosen on training time
        columns = [c for c in TIEBREAKS if c in df.columns]
        everything = np.ones(len(df), dtype=bool)
        hottest = max(columns, key=lambda c: precision_recall(one_pick(everything[train], ids[train], df.loc[train, c].to_numpy()), y[train])[0] or 0)
        hot_p, hot_r = precision_recall(one_pick(everything[holdout], held_ids, df.loc[holdout, hottest].to_numpy()), held_y)
        # XGBoost on the one-pick question: its top coin per moment, the moments ordered by that score
        X = data.matrix(df, data.feature_columns(df))
        s = baseline.fit(X[train], y[train]).predict_proba(X[holdout])[:, 1]
        h = pd.DataFrame({"id": held_ids, "s": s, "y": held_y})
        top = h.loc[h.groupby("id")["s"].idxmax()].sort_values("s", ascending=False)
        hits = top["y"].cumsum().to_numpy()
        xp, xr = hits / np.arange(1, len(top) + 1), hits / max(1, held_y.sum())
        mean = lambda pairs, i: float(np.mean([pr[i] for pr in pairs if pr[i] is not None]))
        row = {"wallet": name, "kind": kind}
        for variant, pairs in scores.items():
            row[f"{variant} P"], row[f"{variant} R"] = mean(pairs, 0), mean(pairs, 1)
        r_one = row["one pick R"]
        row.update({"hottest coin P": hot_p, "hottest coin R": hot_r, "hottest by": hottest,
                    "XGBoost P at one-pick R": float(xp[xr >= r_one].max()) if (xr >= r_one).any() else None,
                    "XGBoost picks": float(top["y"].mean()), "tie-break": "/".join(sorted(set(tiebreaks)))})
        rows.append(row)
        print(f"  as is {row['as is P']:.2f}/{row['as is R']:.2f}   one pick {row['one pick P']:.2f}/{r_one:.2f}   "
              f"hottest {hot_p:.2f}/{hot_r:.2f}   XGBoost at that recall {row['XGBoost P at one-pick R']:.2f}", flush=True)
    pct = lambda x: "--" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x * 100:.0f}%"
    pair = lambda r, v: f"{pct(r.get(v + ' P'))} / {pct(r.get(v + ' R'))}"
    lines = [
        "# Sharpening a finished playbook (no new runs)",
        "",
        "Held-out time; precision / recall; means of the agent's runs. *One pick*: when the playbook says yes to",
        "several coins of a moment, keep the strongest rule's coin, then the one with the most buying (column chosen",
        "on training time). *Hottest coin*: no rules, each moment's top coin by one column. *XGBoost at that recall*:",
        "XGBoost's top coin per moment, keeping its most confident moments, at the one-pick playbook's recall.",
        "",
        "| wallet | kind | as is | one pick | drop weak rules | both runs agree | hottest coin | XGBoost at that recall | tie-break |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(f"| {r['wallet']} | {r['kind']} | {pair(r, 'as is')} | {pair(r, 'one pick')} | {pair(r, 'drop weak rules')} | "
                     f"{pair(r, 'both runs agree')} | {pair(r, 'hottest coin')} | {pct(r['XGBoost P at one-pick R'])} | {r['tie-break']} |")
    for kind in ("bot", "copytrader", "human"):
        rs = [r for r in rows if r["kind"] == kind]
        if rs:
            m = {k: float(np.nanmean([r[k] if r.get(k) is not None else np.nan for r in rs]))
                 for k in rs[0] if k not in ("wallet", "kind", "hottest by", "tie-break")}
            lines.append(f"| *mean, {kind}* | ({len(rs)}) | {pair(m, 'as is')} | {pair(m, 'one pick')} | {pair(m, 'drop weak rules')} | "
                         f"{pair(m, 'both runs agree')} | {pair(m, 'hottest coin')} | {pct(m['XGBoost P at one-pick R'])} | |")
    with open(os.path.join(RESULTS, "playbook_variants.md"), "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(RESULTS, "playbook_variants.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
        w.writeheader()
        w.writerows(rows)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
