"""The study's finished playbooks and its XGBoost baseline on data collected after the study, scored by the
same fixed code as the judge (judge.fire, scorekeeper). No model is called and no playbook is changed.

- later: the weeks after the study window (experiments/config_after_window.toml). Every finished playbook,
  as it was submitted, on time after everything it was written and tested on, and the baseline fitted on
  the same training weeks as in the study. The study held out random weeks inside its window, so this is
  the test of whether the rules last. Leader-history counts (lead_*_followed) come from the study's
  training weeks only, as the agent saw them. Moments of coins the wallet had already bought in the study
  window are left out.
- wider: the slow traders' wider comparison set (experiments/config_slow_traders.toml): the study's weeks,
  with skipped coins up to 3 days old and quiet up to 15 minutes, so fewer buys are set aside. Playbooks
  are scored as they are, on its held-out weeks and on the buys the study had set aside (which the agent
  never saw, in any week); the baseline is refitted on its training weeks, as on any new data.

    python -m study.rescore later --data <folder>      # the TRADER_DATA_DIR the collection used
    python -m study.rescore wider --data <folder> [--wallet 5yrg ...]

Writes results/later_weeks.md and .json, or results/wider_set.md and .json.
"""
import argparse, json, os

import numpy as np
import pandas as pd

from . import baseline, data, evaluate, judge, rules_vs_model, scorekeeper

RESULTS = evaluate.RESULTS
CHECK = 0.005  # the held-out score recomputed here may differ from the stored one by rounding only


def table_in(folder, wallet):
    return os.path.join(folder, "final", f"{wallet}.csv")


def runs(wallet):
    """Every finished run of the wallet: (condition, stamp, playbook, seed, hidden groups)."""
    return [(mode + "".join(f"-no-{h}" for h in hide), stamp, playbook, run.get("seed", 0), hide)
            for mode, hide, stamp, playbook, run in evaluate.runs_of(wallet)]


def stored(playbook):
    held = ((playbook.get("scores") or {}).get("holdout") or {}).get("playbook") or {}
    return held.get("precision"), held.get("recall")


def score_playbook(frame, parts, labels, playbook, hide):
    fired, problems = judge.fire(frame, parts, hide, playbook.get("features"), playbook.get("rules"))
    out = {part: scorekeeper.playbook_scores(fired[part], labels[mask]) for part, mask in parts.items()}
    out["problems"] = problems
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


def later(wallet, folder):
    study, _, _ = kept(data.load(data.path_for(wallet)))
    new, aside, moments = kept(data.load(table_in(folder, wallet)))
    repeat = new["decision_id"].isin(set(study["decision_id"])).to_numpy()
    repeat_buys = int((repeat & (new["label"] == 1).to_numpy()).sum())
    new = new[~repeat].reset_index(drop=True)
    frame0 = pd.concat([study, new], ignore_index=True)
    is_later = np.r_[np.zeros(len(study), bool), np.ones(len(new), bool)]
    labels = frame0["label"].to_numpy()
    out = {"wallet": wallet, "later": {"from": str(new["t"].min()), "to": str(new["t"].max()),
                                       "rows": len(new), "buys": int(new["label"].sum()),
                                       "set_aside": aside, "moments_in_file": moments,
                                       "already_bought_in_study": repeat_buys},
           "runs": [], "baseline": {}}
    frames = {}
    for condition, stamp, playbook, seed, hide in runs(wallet) + [("baseline", None, None, 0, ())]:
        if seed not in frames:
            train_s, hold_s, unit, held = data.split(study, seed)
            train = np.r_[train_s, np.zeros(len(new), bool)]
            holdout = np.r_[hold_s, np.zeros(len(new), bool)]
            frame = frame0.copy()
            for column, values in data.leader_history(frame, train).items():
                frame[column] = values
            frames[seed] = (frame, train, {"holdout": holdout, "later": is_later})
        frame, train, parts = frames[seed]
        if condition == "baseline":
            out["baseline"] = model_scores(frame, train, parts, seed)
            continue
        got = score_playbook(frame, parts, labels, playbook, hide)
        p, r = stored(playbook)
        again = got["holdout"]["playbook"]
        out["runs"].append({
            "condition": condition, "stamp": stamp, "seed": seed, "rules": len(playbook.get("rules") or []),
            "holdout": again, "later": got["later"]["playbook"], "later_rules": got["later"]["rules"],
            "later_base_rate": round(got["later"]["buys"] / max(1, got["later"]["rows"]), 4),
            "matches_stored": p is None or (abs((again["precision"] or 0) - p) <= CHECK and abs((again["recall"] or 0) - r) <= CHECK),
            "problems": got["problems"],
        })
    agent = [x for x in out["runs"] if x["condition"] == "agent"]
    if agent and out["baseline"].get("later"):
        recall = np.mean([x["later"]["recall"] or 0 for x in agent])
        out["baseline"]["later"]["precision_at_agent_recall"] = precision_at(
            out["baseline"]["later"]["_scores"], labels[is_later], recall)
    for part in out["baseline"].values():
        part.pop("_scores", None)
    return out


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
        p, r = stored(playbook)
        out["runs"].append({"condition": condition, "stamp": stamp, "seed": seed,
                            "study_holdout": {"precision": p, "recall": r},
                            **{part: got[part]["playbook"] for part in parts}, "problems": got["problems"]})
    agent = [x for x in out["runs"] if x["condition"] == "agent"]
    if agent:
        df, _, parts = prepared[0]
        recall = np.mean([x["holdout"]["recall"] or 0 for x in agent])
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


def mean_of(rows, condition, part, key):
    return mean([(x[part] or {}).get(key) for x in rows if x["condition"] == condition])


def later_markdown(results, kinds):
    lines = [
        "# The study's playbooks on the weeks after it",
        "",
        "Every playbook as the agent submitted it, scored by the judge's fixed code on weeks collected after the",
        "study window, which nothing in the study saw. *Held out*: the study's own held-out weeks (random weeks",
        "inside the window), recomputed here; it matches the stored score unless marked. *Later*: the new weeks.",
        "XGBoost is fitted on the same training weeks as in the study. Agent numbers are the mean of its runs.",
        "",
        "| wallet | kind | later weeks | buys | set aside | agent P held out → later | R held out → later | single prompt P → later | R → later | XGBoost picks held out → later | shuffled later | XGBoost P at agent's later R |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for o in results:
        L, b, rs = o["later"], o["baseline"], o["runs"]
        flag = "" if all(x["matches_stored"] for x in rs) else " (held out differs from stored)"
        lines.append(
            f"| {o['wallet']}{flag} | {kinds.get(o['wallet'], '')} | {L['from'][:10]} to {L['to'][:10]} | {L['buys']} | "
            f"{pct(L['set_aside'] / L['moments_in_file'] if L['moments_in_file'] else None)} | "
            f"{pct(mean_of(rs, 'agent', 'holdout', 'precision'))} → {pct(mean_of(rs, 'agent', 'later', 'precision'))} | "
            f"{pct(mean_of(rs, 'agent', 'holdout', 'recall'))} → {pct(mean_of(rs, 'agent', 'later', 'recall'))} | "
            f"{pct(mean_of(rs, 'single-prompt', 'holdout', 'precision'))} → {pct(mean_of(rs, 'single-prompt', 'later', 'precision'))} | "
            f"{pct(mean_of(rs, 'single-prompt', 'holdout', 'recall'))} → {pct(mean_of(rs, 'single-prompt', 'later', 'recall'))} | "
            f"{pct((b.get('holdout') or {}).get('picks_bought_coin'))} → {pct((b.get('later') or {}).get('picks_bought_coin'))} | "
            f"{pct(((b.get('later') or {}).get('shuffled') or {}).get('picks_bought_coin'))} | "
            f"{pct((b.get('later') or {}).get('precision_at_agent_recall'))} |")
    lines += ["", "## By kind of wallet (mean over wallets)", "",
              "| kind | wallets | agent P held out → later | R held out → later | XGBoost picks held out → later | XGBoost P at agent's later R |",
              "|---|---|---|---|---|---|"]
    for kind in sorted({kinds.get(o["wallet"], "") for o in results}):
        group = [o for o in results if kinds.get(o["wallet"], "") == kind and o["later"]["buys"] >= MIN_LATER_BUYS]
        if not group:
            continue
        m = lambda f: pct(mean([f(o) for o in group]))
        lines.append(
            f"| {kind} | {len(group)} | {m(lambda o: mean_of(o['runs'], 'agent', 'holdout', 'precision'))} → {m(lambda o: mean_of(o['runs'], 'agent', 'later', 'precision'))} | "
            f"{m(lambda o: mean_of(o['runs'], 'agent', 'holdout', 'recall'))} → {m(lambda o: mean_of(o['runs'], 'agent', 'later', 'recall'))} | "
            f"{m(lambda o: (o['baseline'].get('holdout') or {}).get('picks_bought_coin'))} → {m(lambda o: (o['baseline'].get('later') or {}).get('picks_bought_coin'))} | "
            f"{m(lambda o: (o['baseline'].get('later') or {}).get('precision_at_agent_recall'))} |")
    few = [o["wallet"] for o in results if o["later"]["buys"] < MIN_LATER_BUYS]
    if few:
        lines += ["", f"Left out of the means: {', '.join(few)} (under {MIN_LATER_BUYS} buys in the later weeks)."]
    lines += ["", "## Each rule on the later weeks (the agent's runs)", ""]
    for o in results:
        for x in o["runs"]:
            if x["condition"] != "agent":
                continue
            lines.append(f"**{o['wallet']} {x['stamp']}**: " + "; ".join(
                f"{name} P {pct(s['precision'])} R {pct(s['recall'])}" for name, s in x["later_rules"].items()))
            lines.append("")
    problems = [(o["wallet"], x["stamp"], x["problems"]) for o in results for x in o["runs"] if x["problems"]]
    if problems:
        lines += ["## Code that failed on the new rows", ""] + [f"- {w} {s}: {p}" for w, s, p in problems]
    return "\n".join(lines) + "\n"


MIN_LATER_BUYS = 30  # as evaluate.FEW_HELD_OUT: fewer, and one buy moves a score by over 3 points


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
        "| wallet | set aside study → wider | skipped beyond the study | held-out buys study → wider | agent P study → wider | R study → wider | agent R on recovered buys (all weeks) | XGBoost picks study → wider | on recovered held-out buys | shuffled wider | XGBoost P at agent's R |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for o in results:
        s, w, b, rs = o["study"], o["wider"], o["baseline"], o["runs"]
        share = lambda d: d["set_aside"] / d["moments_in_file"] if d.get("set_aside") is not None and d.get("moments_in_file") else None
        lines.append(
            f"| {o['wallet']} | {pct(share(s))} → {pct(share(w))} | {pct(w.get('skipped_beyond_study'))} | {s['holdout_buys']} → {w['holdout_buys']} | "
            f"{pct(mean([x['study_holdout']['precision'] for x in rs if x['condition'] == 'agent']))} → {pct(mean_of(rs, 'agent', 'holdout', 'precision'))} | "
            f"{pct(mean([x['study_holdout']['recall'] for x in rs if x['condition'] == 'agent']))} → {pct(mean_of(rs, 'agent', 'holdout', 'recall'))} | "
            f"{pct(mean_of(rs, 'agent', 'recovered', 'recall'))} of {w['recovered_buys']} | "
            f"{pct(s['picks'])} → {pct((b.get('holdout') or {}).get('picks_bought_coin'))} | "
            f"{pct((b.get('recovered_holdout') or {}).get('picks_bought_coin'))} of {w['recovered_holdout_buys']} | "
            f"{pct(((b.get('holdout') or {}).get('shuffled') or {}).get('picks_bought_coin'))} | "
            f"{pct((b.get('holdout') or {}).get('precision_at_agent_recall'))} |")
    same = [o["wallet"] for o in results if o["study"].get("holdout_groups") not in (None, o["wider"]["holdout_groups"])]
    lines += ["", "Held-out weeks are the study's own" + (f", except for {', '.join(same)}." if same else " for every wallet.")]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["later", "wider"])
    ap.add_argument("--data", required=True, help="the folder the collection wrote to (its TRADER_DATA_DIR)")
    ap.add_argument("--wallet", action="append", help="only these wallets (default: every study wallet in the folder)")
    a = ap.parse_args()
    kinds = dict(evaluate.wallets())
    names = a.wallet or [w for w in kinds if os.path.exists(table_in(a.data, w))]
    results = []
    for w in names:
        print(w, flush=True)
        results.append(later(w, a.data) if a.what == "later" else wider(w, a.data))
    stem = {"later": "later_weeks", "wider": "wider_set"}[a.what]
    with open(os.path.join(RESULTS, stem + ".json"), "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, default=str)
    text = later_markdown(results, kinds) if a.what == "later" else wider_markdown(results)
    with open(os.path.join(RESULTS, stem + ".md"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
