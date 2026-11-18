"""Does a candidate set of columns help? The test every candidate in docs/experiments.md goes through.

A candidate set is a side file per wallet, data/final/<wallet>_<set>.csv, keyed by decision_id and coin
and built as of the moment (no later information). For each wallet, on the study's fixed training and
held-out parts:

- each new column, bought against skipped coins: how often it is filled, its mean, and how well it
  alone separates them (AUC, 0.5 = not at all);
- XGBoost picks (the bought coin ranked first among its moment's coins) and precision at the agent's
  recall, without and with the set;
- the shuffled-label test without and with the set: the set must not lift it (chance is 1 in 1 + the
  skipped coins per moment, about 9%, but it varies by period), else the set leaks the answer.

Only if XGBoost gains is it worth giving the columns to the agent. Writes results/feature_test_<set>.md.

    python -m study.feature_test --set market [--only decu,truno] [--kind human] [--since 2026-10-03]
                                 [--seeds 3] [--shuffles 20]

--since keeps moments from that day on, for sets whose source covers only part of the window; both
runs (with and without) then use the same rows. --seeds and --shuffles repeat the XGBoost runs and the
shuffled test and report means, for a small gain or a shuffled score off chance on a small wallet.
"""
import argparse, json, os

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from project_paths import DATA_DIR
from . import baseline, data, evaluate, scorekeeper
from .rules_vs_model import curve


def side_file(name, set_name):
    return os.path.join(DATA_DIR, "final", f"{name}_{set_name}.csv")


def with_set(name, df, set_names):
    """The rows with every named set's columns joined on (sets are comma-separated)."""
    new = []
    for set_name in set_names.split(","):
        extra = pd.read_csv(side_file(name, set_name))
        cols = [c for c in extra.columns if c not in ("decision_id", "coin") and c not in df.columns]
        df = df.merge(extra[["decision_id", "coin"] + cols], on=["decision_id", "coin"], how="left", validate="one_to_one")
        new += cols
    return df, new


def fit(X, y, seed):
    """baseline.fit with another random seed: XGBoost samples rows and columns, so a small gain can be
    luck; --seeds repeats the comparison to tell."""
    import xgboost as xgb_lib
    pos = max(1, int(y.sum()))
    model = xgb_lib.XGBClassifier(**{**baseline.PARAMS, "random_state": seed}, scale_pos_weight=(len(y) - pos) / pos)
    return model.fit(X, y)


def xgb(df, train, holdout, columns, r_agent, shuffle=False, seed=0):
    X = data.matrix(df, columns)
    y = df["label"].to_numpy()
    ids = df.loc[holdout, "decision_id"].to_numpy()
    target = np.random.default_rng(seed).permutation(y[train]) if shuffle else y[train]
    s = fit(X[train], target, seed).predict_proba(X[holdout])[:, 1]
    picks = scorekeeper.ranking_scores(s, y[holdout], ids)["picks_bought_coin"]
    precision, recall = curve(s, y[holdout])
    return picks, float(precision[recall >= r_agent].max())


def column_stats(df, columns):
    bought = df["label"] == 1
    out = {}
    for c in columns:
        x = pd.to_numeric(df[c], errors="coerce")
        auc = None
        if x.notna().sum() >= 50 and x.nunique() > 1:
            a = roc_auc_score(bought, x.fillna(x.min() - 1))
            auc = max(a, 1 - a)
        out[c] = {"filled bought": x[bought].notna().mean(), "filled skipped": x[~bought].notna().mean(),
                  "mean bought": x[bought].mean(), "mean skipped": x[~bought].mean(), "alone AUC": auc}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", required=True, help="the side files' suffix: data/final/<wallet>_<set>.csv")
    ap.add_argument("--only", default="")
    ap.add_argument("--kind", default="human", help="which kind of wallet (human, bot, copytrader, all)")
    ap.add_argument("--since", help="keep moments from this day on (YYYY-MM-DD)")
    ap.add_argument("--min-buys", type=int, default=30, help="skip wallets with fewer held-out buys (their scores are noise)")
    ap.add_argument("--seeds", type=int, default=1, help="repeat with this many XGBoost seeds and report the means")
    ap.add_argument("--shuffles", type=int, default=1, help="repeat the shuffled test with this many shufflings and report the means")
    a = ap.parse_args()
    only = {n for n in a.only.split(",") if n}
    with open(os.path.join(evaluate.RESULTS, "uncertainty.json"), encoding="utf-8") as f:
        agent = {w["wallet"]: w["conditions"].get("agent") for w in json.load(f)["wallets"]}
    rows, stats = [], {}
    for name, kind in evaluate.wallets():
        if (a.kind != "all" and kind != a.kind) or (only and name not in only) or \
                not all(os.path.exists(side_file(name, s)) for s in a.set.split(",")):
            continue
        df, train, holdout, _, _ = data.prepare(name)
        df, new = with_set(name, df, a.set)
        if a.since:
            keep = (df["t"].dt.tz_localize(None) >= pd.Timestamp(a.since)).to_numpy()
            df, train, holdout = df[keep].reset_index(drop=True), train[keep], holdout[keep]
            if not holdout.any() or not train.any():
                print(f"{name}: no held-out or no training moments after {a.since}; skipped", flush=True)
                continue
        held_buys = int(df.loc[holdout, "label"].sum())
        if held_buys < a.min_buys:
            print(f"{name}: {held_buys} held-out buys, under {a.min_buys}; skipped", flush=True)
            continue
        base = [c for c in data.feature_columns(df) if c not in new]
        r = agent[name]["alone"]["recall"]
        runs = [(xgb(df, train, holdout, base, r, seed=s), xgb(df, train, holdout, base + new, r, seed=s)) for s in range(a.seeds)]
        b_picks, b_p = np.mean([b[0] for b, _ in runs]), np.mean([b[1] for b, _ in runs])
        w_picks, w_p = np.mean([w[0] for _, w in runs]), np.mean([w[1] for _, w in runs])
        # Shuffled labels with and without the set: chance on these rows is 1 in (1 + skipped coins per
        # moment), which differs between periods, so a leak shows as the set lifting the shuffled score.
        # One shuffling can land well off chance on a wallet with few held-out buys; --shuffles averages.
        leaks = [(xgb(df, train, holdout, base, r, shuffle=True, seed=s)[0], xgb(df, train, holdout, base + new, r, shuffle=True, seed=s)[0])
                 for s in range(a.shuffles)]
        leak_base, leak = np.mean([l[0] for l in leaks]), np.mean([l[1] for l in leaks])
        rows.append({"wallet": name, "held-out buys": held_buys,
                     "XGB picks": b_picks, "XGB picks + set": w_picks, "XGB P at agent R": b_p,
                     "XGB P at agent R + set": w_p, "shuffled": leak_base, "shuffled + set": leak})
        stats[name] = column_stats(df, new)
        print(f"{name:8} picks {b_picks:.3f} -> {w_picks:.3f}   P at agent R {b_p:.3f} -> {w_p:.3f}   "
              f"shuffled {leak_base:.3f} -> {leak:.3f}", flush=True)
    if not rows:
        raise SystemExit(f"no wallet has data/final/<wallet>_{a.set}.csv")
    t = pd.DataFrame(rows).set_index("wallet")
    pct_cols = [c for c in t.columns if c != "held-out buys"]
    mean = t[pct_cols].mean().to_frame("mean").T
    lines = [f"# Candidate columns: {a.set}", "",
             f"Wallets: {a.kind}{', moments from ' + a.since if a.since else ''}. Held-out time; percent"
             f"{'; XGBoost scores are means over ' + str(a.seeds) + ' seeds' if a.seeds > 1 else ''}"
             f"{'; shuffled scores are means over ' + str(a.shuffles) + ' shufflings' if a.shuffles > 1 else ''}.", "",
             pd.concat([t[pct_cols], mean]).mul(100).round(1).join(t[["held-out buys"]]).to_markdown(), "",
             "## Each new column, bought against skipped coins (all wallets above pooled by mean)", ""]
    cols = sorted({c for s in stats.values() for c in s})
    pooled = {c: {k: np.nanmean([s[c][k] for s in stats.values() if s[c][k] is not None] or [np.nan])
                  for k in ("filled bought", "filled skipped", "mean bought", "mean skipped", "alone AUC")} for c in cols}
    lines.append(pd.DataFrame(pooled).T.round(3).to_markdown())
    path = os.path.join(evaluate.RESULTS, f"feature_test_{a.set.replace(',', '+')}{'_seeds' + str(a.seeds) if a.seeds > 1 else ''}"
                                          f"{'_shuffles' + str(a.shuffles) if a.shuffles > 1 else ''}.md")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines[4:5]))
    print(f"-> {path}")


if __name__ == "__main__":
    main()
