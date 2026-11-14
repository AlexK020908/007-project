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
    from study import rescore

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
    playbook = {"features": [], "rules": [
        {"name": "x", "code": "def rule(row):\n    return (row.get('x') or 0) > 0.5"},
        # Counted on training weeks only: held-out and later buys behind L would make it larger.
        {"name": "follows_L", "code": f"def rule(row):\n    return row.get('lead_prev_wallet_followed') == {followed_in_training}"}]}
    monkeypatch.setattr(rescore, "runs", lambda wallet: [("agent", "s1", playbook, 0, ())])

    out = rescore.later("w", str(tmp_path / "later"))
    assert out["later"]["already_bought_in_study"] == 1 and out["later"]["buys"] == 13  # the repeat coin is left out
    run = out["runs"][0]
    assert run["later_rules"]["x"]["precision"] == 1.0 and run["later_rules"]["x"]["recall"] == 1.0
    assert run["later_rules"]["follows_L"]["recall"] == 1.0
    assert run["matches_stored"] and not run["problems"]
    assert out["baseline"]["later"]["moments"] == 13
