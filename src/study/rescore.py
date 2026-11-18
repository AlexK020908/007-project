"""The study's finished playbooks and its XGBoost baseline on the slow traders' wider comparison set
(experiments/config_slow_traders.toml): the study's weeks, with skipped coins up to 3 days old and quiet
up to 15 minutes, so fewer buys are set aside. Scored by the same fixed code as the judge (judge.fire,
judge.answers). No model is called and no playbook is changed: playbooks are scored as they were submitted,
on the wider set's held-out weeks and on the buys the study had set aside (which the agent never saw, in
any week); the baseline is refitted on its training weeks, as on any new data.

    python -m study.rescore --data <folder> [--wallet 5yrg ...]     # the TRADER_DATA_DIR the collection used

Writes results/wider_set.md and .json. The weeks after the study are scored by study.compare --later,
which uses this module's `kept` and `table_in`.
"""
import argparse, json, os

import numpy as np
import pandas as pd

from . import baseline, data, evaluate, judge, rules_vs_model, scorekeeper

RESULTS = evaluate.RESULTS
WAYS = (("alone", "playbook"), ("pick", "one_pick"))  # (name here, name in a playbook's stored scores)


def table_in(folder, wallet):
    return os.path.join(folder, "final", f"{wallet}.csv")


def runs(wallet):
    """Every finished run of the wallet: (condition, stamp, playbook, seed, hidden groups)."""
    return [(mode + "".join(f"-no-{h}" for h in hide), stamp, playbook, run.get("seed", 0), hide)
            for mode, hide, stamp, playbook, run in evaluate.runs_of(wallet)]


def stored(playbook):
    """The held-out precision and recall kept with the playbook, each coin alone and one pick per moment."""
    held = (playbook.get("scores") or {}).get("holdout") or {}
    return {way: {k: (held.get(key) or {}).get(k) for k in ("precision", "recall")} for way, key in WAYS}


def score_playbook(frame, parts, labels, playbook, hide):
    """{part: {"alone": {precision, recall}, "pick": {...}}} for a playbook as it was submitted."""
    fired, problems = judge.fire(frame, parts, hide, playbook.get("features"), playbook.get("rules"))
    out = {"problems": problems}
    for part, mask in parts.items():
        alone, pick = judge.answers(frame[mask], fired[part], playbook.get("rules") or [], playbook.get("thresholds"))
        both = {"alone": scorekeeper.rule_scores(alone, labels[mask]), "pick": scorekeeper.rule_scores(pick, labels[mask])}
        out[part] = {way: {k: s[k] for k in ("precision", "recall")} for way, s in both.items()}
    return out


def model_scores(frame, train, parts, seed=0):
    """XGBoost on every usable column, fitted on `train` (as study.baseline does), and the same model on
    shuffled answers, each scored on every part; also its scores per row, to read it at a playbook's recall."""
    X = data.matrix(frame, data.feature_columns(frame))
    y, ids = frame["label"].to_numpy(), frame["decision_id"].to_numpy()
    model = baseline.fit(X[train], y[train])
    shuffled = baseline.fit(X[train], np.random.default_rng(seed).permutation(y[train]))
    out = {}
    for part, mask in parts.items():
        if not mask.any():
            continue
        s = model.predict_proba(X[mask])[:, 1]
        out[part] = scorekeeper.ranking_scores(s, y[mask], ids[mask])
        out[part]["shuffled"] = scorekeeper.ranking_scores(shuffled.predict_proba(X[mask])[:, 1], y[mask], ids[mask])
        out[part]["_scores"] = s
    return out


def precision_at(scores, labels, recall):
    """XGBoost's precision when a cut on its score finds `recall` of the buys (rules_vs_model's question)."""
    if recall is None or not len(scores) or not labels.sum():
        return None
    precision, got = rules_vs_model.curve(np.asarray(scores), np.asarray(labels))
    i = int(np.searchsorted(got, recall - 1e-9))
    return round(float(precision[min(i, len(precision) - 1)]), 4)


def beyond(df, study):
    """The share of df's skipped coins older or quieter than any skipped coin of the study's table: coins
    the study never compared a buy with."""
    num = lambda d, c: pd.to_numeric(d.loc[d["label"] == 0, c], errors="coerce")
    age, quiet = num(df, "coin_age_s"), num(df, "tape_secs_since_last_trade")
    out = (age > num(study, "coin_age_s").max()) | (quiet > num(study, "tape_secs_since_last_trade").max())
    return round(float(out.mean()), 4)


def kept(df):
    keep, aside, moments, cap = data.comparable(df)
    return df[keep].reset_index(drop=True), aside, moments


def wider(wallet, folder, study_runs=None):
    seeds = sorted({seed for *_, seed, _ in (study_runs or runs(wallet))} | {0})
    study_table = kept(data.load(data.path_for(wallet)))[0]
    study_ids = set(study_table["decision_id"])
    study_base = evaluate.baseline_of(wallet) or {}
    out = {"wallet": wallet, "runs": [], "baseline": {}, "study": {
        "set_aside": study_base.get("moments_set_aside"), "moments_in_file": study_base.get("moments_in_file"),
        "holdout_buys": (study_base.get("buys") or {}).get("holdout"),
        "picks": (study_base.get("holdout_scores") or {}).get("picks_bought_coin"),
        "shuffled_picks": (study_base.get("shuffled_label_test") or {}).get("picks_bought_coin"),
        "holdout_groups": study_base.get("holdout_groups")}}
    prepared = {}
    for seed in seeds:
        df, train, holdout, unit, held = data.prepare(wallet, seed, path=table_in(folder, wallet))
        recovered = (~df["decision_id"].isin(study_ids)).to_numpy()
        prepared[seed] = (df, train, {"holdout": holdout, "recovered": recovered, "recovered_holdout": recovered & holdout})
        if seed == 0:
            out["wider"] = {"set_aside": df.attrs["moments_set_aside"], "moments_in_file": df.attrs["moments_in_file"],
                            "holdout_groups": held, "holdout_buys": int(df.loc[holdout, "label"].sum()),
                            "recovered_buys": int(df.loc[recovered, "label"].sum()),
                            "recovered_holdout_buys": int(df.loc[recovered & holdout, "label"].sum()),
                            "skipped_beyond_study": beyond(df, study_table)}
            out["baseline"] = model_scores(df, train, {"holdout": holdout, "recovered_holdout": recovered & holdout})
    for condition, stamp, playbook, seed, hide in study_runs or runs(wallet):
        df, train, parts = prepared[seed]
        got = score_playbook(df, parts, df["label"].to_numpy(), playbook, hide)
        out["runs"].append({"condition": condition, "stamp": stamp, "seed": seed, "study_holdout": stored(playbook),
                            **{part: got[part] for part in parts}, "problems": got["problems"]})
    agent = [x for x in out["runs"] if x["condition"] == "agent"]
    if agent:
        df, _, parts = prepared[0]
        recall = np.mean([x["holdout"]["alone"]["recall"] or 0 for x in agent])
        out["baseline"]["holdout"]["precision_at_agent_recall"] = precision_at(
            out["baseline"]["holdout"]["_scores"], df.loc[parts["holdout"], "label"].to_numpy(), recall)
    for part in out["baseline"].values():
        part.pop("_scores", None)
    return out


def pct(x):
    return "—" if x is None else f"{x * 100:.0f}%"


def mean(values):
    values = [v for v in values if v is not None]
    return sum(values) / len(values) if values else None


def mean_of(rows, condition, part, way, key):
    return mean([((x[part] or {}).get(way) or {}).get(key) for x in rows if x["condition"] == condition])


def wider_markdown(results):
    lines = [
        "# The slow traders on a wider comparison set",
        "",
        "Skipped coins up to 3 days old (the study: 1 day) and quiet up to 15 minutes (the study: 60 s), over the",
        "study's own weeks, so fewer buys are set aside. Playbooks as submitted, scored by the judge's fixed code;",
        "XGBoost refitted on the training weeks. *Recovered*: buys the study set aside that this set keeps; the",
        "agent never saw them, in any week. *Skipped beyond the study*: skipped coins older or quieter than any",
        "the study compared with. The bought coins are the same, so a precision that rises with that share says",
        "the comparison got easier, not that the playbook explains more. Agent numbers are the mean of its runs.",
        "",
        "| wallet | set aside study → wider | skipped beyond the study | held-out buys study → wider | agent, each coin alone: P study → wider | R study → wider | agent, one pick: P study → wider | R study → wider | agent R on recovered buys (each coin alone, all weeks) | XGBoost picks study → wider | on recovered held-out buys | shuffled wider | XGBoost P at agent's R (each coin alone) |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for o in results:
        s, w, b, rs = o["study"], o["wider"], o["baseline"], o["runs"]
        share = lambda d: d["set_aside"] / d["moments_in_file"] if d.get("set_aside") is not None and d.get("moments_in_file") else None
        cells = []
        for way in ("alone", "pick"):
            for key in ("precision", "recall"):
                cells.append(f"{pct(mean_of(rs, 'agent', 'study_holdout', way, key))} → {pct(mean_of(rs, 'agent', 'holdout', way, key))}")
        lines.append(
            f"| {o['wallet']} | {pct(share(s))} → {pct(share(w))} | {pct(w.get('skipped_beyond_study'))} | {s['holdout_buys']} → {w['holdout_buys']} | "
            + " | ".join(cells) + " | "
            f"{pct(mean_of(rs, 'agent', 'recovered', 'alone', 'recall'))} of {w['recovered_buys']} | "
            f"{pct(s['picks'])} → {pct((b.get('holdout') or {}).get('picks_bought_coin'))} | "
            f"{pct((b.get('recovered_holdout') or {}).get('picks_bought_coin'))} of {w['recovered_holdout_buys']} | "
            f"{pct(((b.get('holdout') or {}).get('shuffled') or {}).get('picks_bought_coin'))} | "
            f"{pct((b.get('holdout') or {}).get('precision_at_agent_recall'))} |")
    same = [o["wallet"] for o in results if o["study"].get("holdout_groups") not in (None, o["wider"]["holdout_groups"])]
    lines += ["", "Held-out weeks are the study's own" + (f", except for {', '.join(same)}." if same else " for every wallet.")]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True, help="the folder the collection wrote to (its TRADER_DATA_DIR)")
    ap.add_argument("--wallet", action="append", help="only these wallets (default: every study wallet in the folder)")
    a = ap.parse_args()
    kinds = dict(evaluate.wallets())
    names = a.wallet or [w for w in kinds if os.path.exists(table_in(a.data, w))]
    results = []
    for w in names:
        print(w, flush=True)
        results.append(wider(w, a.data))
    with open(os.path.join(RESULTS, "wider_set.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, default=str)
    text = wider_markdown(results)
    with open(os.path.join(RESULTS, "wider_set.md"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
