"""The study's fixed parts: which moments are kept, the held-out split, the columns that may be
features, the scorer, and the sandbox that runs the agent's code."""
import numpy as np
import pandas as pd
import pytest

from study import data, sandbox, scorekeeper


def moments(rows):
    """rows: (decision, label, coin age s, trades before, secs since last trade)."""
    df = pd.DataFrame(rows, columns=["decision_id", "label", "coin_age_s", "tape_trades", "tape_secs_since_last_trade"])
    df["coin"] = [f"c{i}" for i in range(len(df))]
    return df


def test_moments_no_skipped_coin_could_resemble_are_set_aside():
    df = moments([
        ("a", 1, 30, 5, 1), ("a", 0, 40, 3, 2), ("a", 0, 500, 9, 60),      # fine
        ("b", 1, 900, 5, 1), ("b", 0, 20, 2, 1),                            # older than any skipped coin
        ("c", 1, None, 5, 1), ("c", 0, 20, 2, 1),                           # launch not on record
        ("d", 1, 10, 0, None), ("d", 0, 20, 2, 1),                          # no trade before the buy
        ("e", 1, 100, 4, 75), ("e", 0, 20, 2, 1),                           # quiet longer than any skipped coin
    ])
    keep, aside, total, cap = data.comparable(df)
    assert (aside, total, cap) == (4, 5, 500.0)
    assert set(df.loc[keep, "decision_id"]) == {"a"}


def test_the_held_out_part_is_whole_weeks_and_the_same_for_the_same_seed():
    t = pd.date_range("2026-08-24", periods=8 * 7 * 24, freq="h", tz="UTC")
    df = pd.DataFrame({"t": t})
    train, hold, unit, held = data.split(df, seed=0)
    assert unit == "week" and len(held) == 2
    assert not (train & hold).any() and (train | hold).all()
    weeks = df["t"].dt.tz_localize(None).dt.to_period("W-SUN").astype(str)
    assert set(weeks[hold]) == set(held)
    assert data.split(df, seed=0)[3] == held
    # Four weeks are too few: days are held out instead.
    short = pd.DataFrame({"t": pd.date_range("2026-08-24", periods=4 * 7 * 24, freq="h", tz="UTC")})
    assert data.split(short)[2] == "day"


def test_a_wallet_whose_buys_bunch_up_still_holds_out_a_real_share_of_them():
    # Nine weeks; 90 moments in the first three, one in each of the other six.
    t = list(pd.date_range("2026-08-24", periods=90, freq="5h", tz="UTC")) + \
        [pd.Timestamp("2026-08-24", tz="UTC") + pd.Timedelta(weeks=w, hours=1) for w in range(3, 9)]
    df = pd.DataFrame({"t": t, "decision_id": [f"m{i}" for i in range(len(t))]})
    for seed in range(20):
        train, hold, unit, held = data.split(df, seed=seed)
        assert hold.sum() >= 0.1 * len(df) and train.any(), (seed, held, hold.sum())


def test_columns_known_only_after_the_moment_are_never_features():
    df = pd.DataFrame(columns=["decision_id", "label", "coin", "t", "tape_sol_in", "own_pnl_sol", "after_x_5m",
                               "info_found", "info_source", "info_twitter", "who_known_names", "lead_big_sol"])
    cols = data.feature_columns(df)
    assert cols == ["tape_sol_in", "info_twitter", "who_known_names", "lead_big_sol"]
    assert "info_twitter" not in data.feature_columns(df, hide=("offchain",))
    assert data.feature_columns(df, hide=("copytrading",)) == ["tape_sol_in", "info_twitter"]


def test_rule_and_playbook_scores():
    labels = [1, 0, 0, 1, 0, 0, 0, 0, 0, 0]
    s = scorekeeper.rule_scores([1, 1, 0, 0, 0, 0, 0, 0, 0, 0], labels)
    assert (s["precision"], s["recall"], s["lift"]) == (0.5, 0.5, 2.5)
    p = scorekeeper.playbook_scores({"a": [1, 0, 0, 0] + [0] * 6, "b": [0, 0, 0, 1] + [0] * 6}, labels)
    assert p["playbook"]["recall"] == 1.0 and p["playbook"]["unexplained_buys"] == 0.0
    assert scorekeeper.rule_scores([0] * 10, labels)["precision"] is None


def test_a_tie_for_the_top_counts_as_a_share_of_a_pick():
    labels = np.array([1, 0, 0, 1, 0])
    ids = ["m1", "m1", "m1", "m2", "m2"]
    out = scorekeeper.ranking_scores([0.9, 0.9, 0.1, 0.2, 0.8], labels, ids)
    assert out["moments"] == 2 and out["picks_bought_coin"] == 0.25


@pytest.mark.parametrize("code, why", [
    ("import os\ndef rule(row): return True", "imports"),
    ("def rule(row): return open('x')", "open"),
    ("def rule(row): return row.__class__", "_"),
    ("def rule(row): return __builtins__", "__builtins__"),
    ("def feature(row): return 1", "def rule(row)"),
])
def test_the_sandbox_refuses_code_that_reaches_outside(code, why):
    reason = sandbox.check(code, "rule")
    assert reason and why in reason


def test_the_sandbox_reads_only_the_columns_named_and_runs_the_rule():
    code = "def rule(row):\n    return (row.get('a') or 0) > 1 and row['b'] == 'x'"
    assert sandbox.columns_read(code, "rule") == ["a", "b"]
    assert sandbox.columns_read("def rule(row):\n    return len(row) > 1", "rule") is None
    values, problem = sandbox.run(code, "rule", [{"a": 2, "b": "x"}, {"a": 0, "b": "x"}, {"a": 5, "b": "y"}])
    assert values == [True, False, False] and problem is None


def test_the_buys_shown_behind_a_playbook_are_buys_its_rules_caught_with_who_was_in_first():
    from study import examples
    features = [{"name": "right_behind", "code": "def feature(row):\n    return (row.get('lead_prev_slots_before') or 9) <= 1"}]
    rules = [{"name": "copy", "code": "def rule(row):\n    return bool(row.get('right_behind'))"},
             {"name": "decu_in", "code": "def rule(row):\n    return bool(row.get('who_known_names'))"},
             {"name": "hot", "code": "def rule(row):\n    return (row.get('tape_sol_in') or 0) > 5"}]
    # A rule reading an agent feature that reads lead_ columns shows the wallet it followed.
    assert [examples.signal_kinds(r, features) for r in rules] == [{"prev"}, {"known"}, set()]
    sub = pd.DataFrame({
        "t": pd.date_range("2026-09-01", periods=6, freq="h", tz="UTC"), "label": [1, 0, 1, 1, 0, 1],
        "coin": [f"coin{i}" for i in range(6)], "coin_ticker": list("ABCDEF"), "t_slot": range(100, 106),
        "own_first_buy_sol": 1.0, "own_pnl_sol": [0.5, None, -1, 2, None, 0],
        "lead_prev_wallet": ["Leader1111111111", "x", "y", "z", "w", "v"], "lead_prev_slots_before": [0, 5, 5, 5, 5, 5],
        "lead_prev_places_before": [3, 1, 1, 1, 1, 1], "lead_prev_sol": 2.0, "lead_prev_wallet_followed": [4, 0, 0, 0, 0, 0],
        "who_known_names": [None, None, "decu|truno", None, None, None], "who_secs_since_known_buy": [None, None, 12, None, None, None]})
    fired = {"copy": [1, 1, 0, 0, 0, 0], "decu_in": [0, 0, 1, 0, 0, 0], "hot": [0, 0, 0, 1, 1, 0]}
    found = examples.pick(sub, fired, {"features": features, "rules": rules}, addresses={"decu": "DecuAddress"})
    copy, decu_in, hot = found["rules"]
    assert copy["caught"] == 1 and [e["ticker"] for e in copy["examples"]] == ["A"]  # B was skipped, not bought
    lead = copy["examples"][0]["leaders"][0]
    assert (lead["wallet"], lead["blocks_before"], lead["places_before"], lead["followed_before"]) == ("Leader1111111111", 0, 3, 4)
    known = decu_in["examples"][0]["known"]
    assert known["names"] == ["decu", "truno"] and known["addresses"] == {"decu": "DecuAddress"} and known["secs_before"] == 12
    assert hot["examples"][0]["leaders"] == [] and hot["examples"][0]["known"] is None
    assert (found["buys"], found["missed"], [e["ticker"] for e in found["unexplained"]]) == (4, 1, ["F"])
    md = examples.markdown(found, "w")
    assert "(https://solscan.io/block/100)" in md and "[decu](https://solscan.io/account/DecuAddress)" in md


def test_agent_runs_wait_while_the_launch_index_is_down_and_baselines_still_run(monkeypatch, tmp_path):
    from study import run_all
    ran = []
    monkeypatch.setattr(run_all, "RESULTS", str(tmp_path))
    monkeypatch.setattr(run_all, "wallets", lambda: ["w"])
    monkeypatch.setattr(run_all, "data_mtime", lambda name: 1.0)
    monkeypatch.setattr(run_all, "pending", lambda names, failed, repeats=1: [("w", "agent", ()), ("w", "baseline", ())])
    monkeypatch.setattr(run_all.qdrant_index, "reachable", lambda: False)
    monkeypatch.setattr(run_all.subprocess, "run", lambda args, **kw: ran.append(args) or type("P", (), {"returncode": 0, "stdout": "", "stderr": ""})())
    monkeypatch.setattr(run_all.sys, "argv", ["run_all"])
    run_all.main()
    modules = [a[a.index("-m") + 1] for a in ran]
    assert "study.baseline" in modules and "study.agent" not in modules
    assert "launch index" in (tmp_path / "run_all.log").read_text(encoding="utf-8")


def test_finished_playbooks_score_on_later_weeks_with_leader_counts_from_training_weeks_only(monkeypatch, tmp_path):
    from study import compare, rescore

    def table(days, start, repeat=None):
        """One moment a day: a buy right behind wallet L (x=1) and two skipped coins (x=0)."""
        rows = []
        for d in range(days):
            t = (pd.Timestamp(start) + pd.Timedelta(days=d, hours=12)).strftime("%Y-%m-%d %H:%M:%S UTC")
            coin = repeat if repeat and d == 0 else f"{start}-{d}"
            for k, label in enumerate((1, 0, 0)):
                rows.append({"decision_id": coin, "label": label, "coin": coin if label else f"{coin}-s{k}", "t": t,
                             "coin_age_s": 60 + k, "tape_trades": 5, "tape_secs_since_last_trade": 1, "x": float(label),
                             "lead_prev_wallet": "L" if label else None, "lead_prev_slots_before": 0 if label else None,
                             "lead_big_wallet": None, "lead_big_slots_before": None})
        return pd.DataFrame(rows)

    for folder, df in (("study", table(70, "2026-08-03")), ("later", table(14, "2026-10-12", repeat="2026-08-03-5"))):
        (tmp_path / folder / "final").mkdir(parents=True)
        df.to_csv(tmp_path / folder / "final" / "w.csv", index=False)
    monkeypatch.setattr(data, "FINAL", str(tmp_path / "study" / "final"))
    study, _, _ = rescore.kept(data.load(data.path_for("w")))
    train, _, _, _ = data.split(study, 0)
    followed_in_training = int(((study["label"] == 1).to_numpy() & train).sum())
    sign = lambda name, code: {"name": name, "points": 1, "code": "def rule(row):\n    return " + code}
    # Counted on training weeks only: held-out and later buys behind L would make the count larger.
    follows = sign("follows_L", f"row.get('lead_prev_wallet_followed') == {followed_in_training}")
    both = {"features": [], "rules": [sign("x", "(row.get('x') or 0) > 0.5"), follows],
            "thresholds": {"buy_at": 2.0, "pick_at": 2.0, "tie": None}}

    frame, parts = compare.table("w", str(tmp_path / "later"))
    y = frame["label"].to_numpy().astype(bool)
    assert int(y[parts["later"]].sum()) == 13  # the coin already bought in the study is left out
    assert not (parts["later"] & (parts["train"] | parts["holdout"])).any()
    scores = compare.playbook_scores(frame, parts, y, both)
    for part in ("holdout", "later"):  # every buy shows both signs, also on weeks no count was taken from
        assert scores[part]["alone"] == {"precision": 1.0, "recall": 1.0, "f1": 1.0}
        assert scores[part]["pick"]["recall"] == 1.0
    # with no rules at all, the busiest coin still picks one coin a moment
    moments = pd.factorize(frame["decision_id"])[0]
    busiest, column = compare.busiest_scores(frame, parts, y, moments)
    assert column in frame.columns and busiest["later"]["alone"] is None
    assert busiest["later"]["pick"]["recall"] is not None


def test_the_single_prompt_sees_buy_moments_drawn_from_across_the_training_weeks():
    from types import SimpleNamespace
    from study import agent
    days = pd.date_range("2026-08-24", periods=100, freq="D", tz="UTC")
    df = pd.DataFrame({"t": np.repeat(days, 3), "decision_id": np.repeat([f"m{i}" for i in range(100)], 3),
                       "label": np.tile([1, 0, 0], 100)})
    study = SimpleNamespace(df=df, labels=df["label"].to_numpy())
    sample = agent.example_moments(study, n=10, seed=0)
    moments = sample["decision_id"].unique()
    assert len(moments) == 10 and len(sample) == 30  # every skipped coin of each chosen moment comes along
    assert sample["t"].max() - sample["t"].min() > pd.Timedelta(days=30)  # not the first ten days
    assert set(moments) == set(agent.example_moments(study, n=10, seed=0)["decision_id"])  # seeded


def test_the_agents_tools_see_no_held_out_moment_and_no_hidden_column(monkeypatch, tmp_path):
    from study import tools
    rows = []
    for d in range(70):  # ten weeks, one moment a day: a buy and two skipped coins
        t = (pd.Timestamp("2026-08-03") + pd.Timedelta(days=d, hours=12)).strftime("%Y-%m-%d %H:%M:%S UTC")
        for k, label in enumerate((1, 0, 0)):
            rows.append({"decision_id": f"m{d}", "label": label, "coin": f"c{d}-{k}", "t": t, "coin_age_s": 60 + k,
                         "tape_trades": 5, "tape_secs_since_last_trade": 1, "x": float(label),
                         "info_description": "a coin", "lead_prev_wallet": None, "lead_prev_slots_before": None})
    (tmp_path / "final").mkdir()
    pd.DataFrame(rows).to_csv(tmp_path / "final" / "w.csv", index=False)
    monkeypatch.setattr(data, "FINAL", str(tmp_path / "final"))
    df, train, holdout, _, _ = data.prepare("w", 0)
    held_ids = set(df.loc[holdout, "decision_id"])
    assert held_ids  # the split held something out

    study = tools.Study("w", hide=("offchain",), seed=0, state_path=str(tmp_path / "state.json"))
    assert not held_ids & set(study.df["decision_id"])          # no held-out moment reaches the tools
    assert len(study.df) == int(train.sum())
    assert "info_description" not in study.df.columns and "info_description" not in study.available()
    assert "x" in study.available()


def test_a_point_scored_playbook_is_scored_each_coin_alone_and_one_pick_per_moment():
    y = np.array([1, 0, 0, 1, 0, 0, 1, 0, 0])
    moment = np.array([0, 0, 0, 1, 1, 1, 2, 2, 2])
    score = np.array([3, 3, 1, 2, 3, 0, 1, 0, 0])
    tie = np.array([5, 9, 0, 1, 1, 1, 2, 2, 2])
    # the top score of each moment; a tie keeps both coins unless a tie-break column separates them
    assert scorekeeper.one_pick(score >= 1, moment, score).tolist() == [True, True, False, False, True, False, True, False, False]
    assert scorekeeper.one_pick(score >= 1, moment, score, tie).tolist() == [False, True, False, False, True, False, True, False, False]
    assert not scorekeeper.one_pick(score >= 4, moment, score).any()  # no coin reaches the floor: no pick
    s = scorekeeper.points_scores(score, y, moment, buy_at=2, pick_at=1, tie=tie)
    assert (s["playbook"]["says_yes"], s["playbook"]["of_which_bought"]) == (4, 2)
    assert (s["one_pick"]["says_yes"], s["one_pick"]["of_which_bought"]) == (3, 1)
    # thresholds are the ones with the best F1 on the rows given
    th = scorekeeper.best_thresholds(np.array([2, 0, 0, 2, 1, 0, 2, 1, 1]), y, moment)
    assert (th["buy_at"], th["pick_at"], th["tie"]) == (2.0, 1.0, None)


def test_a_playbooks_answers_are_each_coin_alone_and_one_pick_per_moment():
    from study import judge
    sub = pd.DataFrame({"decision_id": ["a", "a", "b", "b"], "label": [1, 0, 1, 0], "tape_sol_in_5s": [1.0, 2.0, 3.0, 1.0]})
    fired = {"s1": [True, True, True, False], "s2": [True, False, False, False]}
    signs = [{"name": "s1", "points": 1}, {"name": "s2", "points": 2}]
    alone, pick = judge.answers(sub, fired, signs, {"buy_at": 3, "pick_at": 1, "tie": "tape_sol_in_5s"})
    assert alone.tolist() == [True, False, False, False]  # only the first coin reaches 3 points
    assert pick.tolist() == [True, False, True, False]    # the top-scoring coin of each moment
    # the earlier form, yes/no rules without thresholds: a yes when any rule fires, both ways
    alone, pick = judge.answers(sub, fired, signs)
    assert alone.tolist() == pick.tolist() == [True, True, True, False]


def test_the_agents_tools_keep_validation_weeks_apart_and_score_a_checklist_on_them(monkeypatch, tmp_path):
    from study import agent, checklist, judge, tools2
    rng = np.random.default_rng(0)
    rows = []
    for d in range(84):  # twelve weeks, one moment a day: a buy and three skipped coins
        t = (pd.Timestamp("2026-08-03") + pd.Timedelta(days=d, hours=12)).strftime("%Y-%m-%d %H:%M:%S UTC")
        for k, label in enumerate((1, 0, 0, 0)):
            rows.append({"decision_id": f"m{d}", "label": label, "coin": f"c{d}-{k}", "t": t, "coin_age_s": 60,
                         "tape_trades": 5, "tape_secs_since_last_trade": 1, "tape_sol_in_5s": float(rng.random()),
                         "x": float(rng.random() < (0.9 if label else 0.05)), "noise": float(rng.random()),
                         "lead_prev_wallet": None, "lead_prev_slots_before": None})
    (tmp_path / "final").mkdir()
    pd.DataFrame(rows).to_csv(tmp_path / "final" / "w.csv", index=False)
    monkeypatch.setattr(data, "FINAL", str(tmp_path / "final"))
    df, train, holdout, _, _ = data.prepare("w", 0)

    study = tools2.Study2("w", state_path=str(tmp_path / "state.json"))
    explored, validation, held = set(study.df["decision_id"]), set(study.val_df["decision_id"]), set(df.loc[holdout, "decision_id"])
    assert validation and not explored & validation and not (explored | validation) & held
    assert explored | validation == set(df.loc[train, "decision_id"])  # validation comes out of the training weeks

    suggested = study.suggest_checklist(3)
    assert suggested["signs"][0]["description"].startswith("x >=")  # the learner finds the column that matters first
    sign = {"name": "has_x", "description": "x is set", "code": "def rule(row):\n    return (row.get('x') or 0) >= 1", "points": 2}
    out = study.evaluate([sign], tie="tape_sol_in_5s", final=True)
    assert out["validation"]["one_pick"]["precision"] > 0.6 and out["submitted"]
    assert out["where_the_model_disagrees"]["moments"] == len(explored)
    assert out["the_bar_to_beat_on_validation"] == suggested["the_bar_to_beat_on_validation"]
    th = study.state["final_thresholds"]
    assert (th["buy_at"], th["pick_at"], th["tie"]) == (2.0, 2.0, "tape_sol_in_5s")
    with pytest.raises(ValueError):
        study.evaluate([{**sign, "points": 5}])  # points are 1 to 3

    # the judge scores the same checklist on held-out rows with the thresholds it was submitted with
    scores = judge.judge("w", (), 0, [], study.state["final_rules"], th)
    assert set(scores["holdout"]) >= {"playbook", "one_pick", "rules"} and scores["holdout"]["one_pick"]["precision"] > 0.6
    assert scores["holdout"]["one_pick"]["says_yes"] <= len(held)  # at most one coin a moment (ties aside)

    # the rule learner alone, as a baseline
    learned = checklist.run("w", n=3)
    assert learned["signs"][0]["column"] == "x" and learned["holdout"]["one_pick"]["precision"] > 0.6

    # the single prompt's reply is made usable before the same code sets its thresholds
    reply = [{**sign, "points": 9}, {**sign, "description": "the same name again"},
             {"name": "broken", "code": "def rule(row):\n    return undefined_name > 1"}, "not a sign",
             {"code": "def rule(row):\n    return (row.get('noise') or 0) > 0.5", "points": 2.0}]
    kept, dropped = agent.usable_signs(study, reply)
    assert [(k["name"], k["points"]) for k in kept] == [("has_x", 3), ("sign_5", 2)]  # points held to 1..3
    assert set(dropped) == {"has_x", "broken"}  # a repeated name and code that fails are left out


def test_systems_are_compared_over_wallets_with_enough_buys_and_a_tie_counts_for_neither():
    from study import compare, report_tables
    same = lambda v: {"precision": v, "recall": v, "f1": v}
    scores = lambda v: {part: {"alone": same(v), "pick": same(v)} for part in ("train", "holdout")}

    def wallet(name, kind, buys, single, agent):
        busiest = {part: {"alone": None, "pick": same(0.3)} for part in ("train", "holdout")}  # it only picks
        return {"wallet": name, "kind": kind, "buys": {"train": 500, "holdout": buys}, "runs": {"agent": 2, "single": 1},
                "busiest": busiest, "single": scores(single), "learner": scores(0.5), "agent": scores(agent),
                "agent_cost": 1.0, "agent_turns": 20.0,
                "xgboost": {"holdout": {"picks": 0.8, "pick_precision_at_recall": 0.9, "alone_precision_at_recall": 0.85}}}

    results = [wallet("a", "human", 100, 0.5, 0.6), wallet("b", "human", 100, 0.5, 0.7), wallet("c", "bot", 100, 0.9, 0.9),
               wallet("d", "human", 5, 0.9, 0.1)]  # d has too few held-out buys to count
    test = compare.against(results, "holdout", "pick", "agent", "single")
    assert (test["higher"], test["wallets"]) == (2, 3)  # c is a tie, d is left out
    assert test["sign_test_p"] == 0.5  # 2 of the 2 wallets that differ
    s = compare.summary(results)
    assert s["wallets"]["holdout"] == {"bot": 1, "copytrader": 0, "human": 2}
    assert round(s["means"]["holdout pick human"]["agent"]["f1"], 2) == 0.65
    assert s["means"]["holdout alone human"]["busiest"] is None and s["means"]["holdout pick human"]["busiest"]["f1"] == 0.3

    # the report's macros and table are built from the same summary
    macros = report_tables.compare_macros({"wallets": results, "summary": s})
    assert "\\newcommand{\\TestHeldPickAgentVsSingleWins}{2}" in macros
    assert all(line.split("{")[1][1:].rstrip("}").isalpha() for line in macros.splitlines())  # LaTeX names are letters only
    assert "Humans (2)" in report_tables.compare_table({"wallets": results, "summary": s})


def test_the_run_audit_counts_what_an_agent_did_between_its_tests():
    from study import run_audit
    calls = [{"tool": tool, "args": args} for tool, args in [
        ("compare", {}), ("leaders", {}), ("train_xgb", {}), ("add_feature", {}), ("evaluate", {}), ("evaluate", {}),
        ("sample_examples", {"label": 0}), ("evaluate", {}), ("train_xgb", {})]]
    f = run_audit.facts({"rules": [1, 2], "features": [1]}, {"turns": 9, "cost_usd": 0.5, "seconds": 120}, calls)
    assert (f["evaluate"], f["tests_in_a_row"], f["test_pairs"]) == (3, 1, 2)
    assert (f["first_model_call"], f["model_after_a_feature"], f["model_after_a_test"]) == (3, 1, 1)
    assert (f["samples_of_skipped"], f["rules"], f["features"], f["minutes"]) == (1, 2, 1, 2.0)


def test_a_claude_api_failure_is_one_plain_sentence_even_inside_exception_groups():
    import anthropic, httpx
    from study import agent
    request = httpx.Request("POST", "https://api.anthropic.com/v1/messages")
    refused = anthropic.AuthenticationError("invalid x-api-key", response=httpx.Response(401, request=request), body=None)
    wrapped = ExceptionGroup("outer", [ExceptionGroup("inner", [refused])])
    assert "ANTHROPIC_API_KEY" in agent.service_error(wrapped)
    assert "network" in agent.service_error(anthropic.APIConnectionError(request=request))
    assert agent.service_error(ValueError("a bug of our own")) is None


def test_the_agent_can_run_without_the_rule_learners_first_checklist():
    from study import mcp_server, prompts
    assert "suggest_checklist" in prompts.system_prompt(())
    assert "suggest_checklist" not in prompts.system_prompt((), starter=False)

    class Study:
        version = 2

    def names(starter):
        import asyncio
        return {t.name for t in asyncio.run(mcp_server.build(Study(), starter).list_tools())}

    assert names(True) - names(False) == {"suggest_checklist"} and len(names(True)) == 8


def test_the_single_prompts_rules_are_read_from_its_answer_and_an_unreadable_answer_is_no_rules():
    from study import agent
    sign = '{"name": "hot", "code": "def rule(row): return True", "points": 2}'
    assert agent.rules_from_text(f"[{sign}]") == ([{"name": "hot", "code": "def rule(row): return True", "points": 2}], None)
    # Words with brackets before the list, and the list in a code block, still read as the list.
    assert agent.rules_from_text(f"My signs [see below]:\n```json\n[{sign}]\n```")[0][0]["points"] == 2
    for broken in ('[{"name": "hot",}]', "no list at all", "[1, 2]"):
        rules, problem = agent.rules_from_text(broken)
        assert rules == [] and "no JSON list" in problem


def test_crude_coin_names_are_hidden_in_the_demo_but_ordinary_words_are_not():
    from study import examples
    coin = "So11111111111111111111111111111111111111112"

    def label(ticker, name):
        return examples.coin_label({"coin": coin, "ticker": ticker, "name": name})

    assert label("ASS", "Big Ass Coin") == "So11..1112 (name hidden)"
    assert label("SHITCOIN", None) == "So11..1112 (name hidden)"
    # Short words are matched whole, so they are not found inside ordinary words.
    assert label("CLASS", "Bass Pro") == "$CLASS (Bass Pro)"
    assert label("DOC", "Document") == "$DOC (Document)"
    assert label(None, None) == "So11..1112"
