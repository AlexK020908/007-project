"""The audit's checks, each on made-up rows where the right verdict is known."""
import numpy as np
import pandas as pd

from collect import audit

ME = "Wallet1111111111111111111111111111111111111"


def rows(n_moments=60, skips=5, seed=0):
    """n_moments moments of one bought coin and `skips` skipped ones, all comparable."""
    rng = np.random.default_rng(seed)
    out = []
    for m in range(n_moments):
        for k in range(skips + 1):
            out.append({"decision_id": f"m{m}", "label": int(k == 0), "coin": f"c{m}_{k}",
                        "t": pd.Timestamp("2026-09-01") + pd.Timedelta(minutes=m),
                        "coin_age_s": float(rng.integers(5, 300)), "tape_trades": 5, "tape_secs_since_last_trade": 3.0,
                        "tape_sol_in": float(rng.normal(10 if k == 0 else 5, 3)),
                        "waiters_failed_txs": 0, "waiters_secs_since_first_fail": np.nan,
                        "who_buyers_30s": "A|B"})
    return pd.DataFrame(out)


def marks(fn, *args):
    r = audit.Report("x")
    fn(r, *args)
    return r.marks


def test_one_bought_coin_per_moment_and_no_repeats():
    df = rows()
    assert marks(audit.structure, df) == ["PASS", "PASS", "PASS"]
    df.loc[1, "label"] = 1
    assert marks(audit.structure, df)[0] == "FAIL"
    assert marks(audit.structure, pd.concat([rows(), rows().head(1)]))[2] == "FAIL"


def test_the_wallet_among_the_buyers_before_its_own_buy_fails():
    df = rows()
    assert marks(audit.moment, df, ME) == ["PASS"]
    df.loc[0, "who_buyers_30s"] = f"A|{ME}"
    assert marks(audit.moment, df, ME) == ["FAIL"]


def test_a_count_left_empty_for_skipped_coins_is_a_leak():
    df = rows()
    df["creator_coins_bought_before"] = np.where(df["label"] == 1, 2.0, np.nan)  # the old bug
    assert "FAIL" in marks(audit.leaks, df)


def test_an_event_column_empty_when_nothing_happened_is_not_a_leak_if_it_agrees_with_its_count():
    df = rows()
    bought = df["label"] == 1
    df.loc[bought, "waiters_failed_txs"] = 3
    df.loc[bought, "waiters_secs_since_first_fail"] = 12.0
    got = marks(audit.leaks, df)
    assert "FAIL" not in got
    # The same column filled while its count says nothing happened is caught.
    df.loc[~bought & (df.index % 7 == 0), "waiters_secs_since_first_fail"] = 5.0
    assert "FAIL" in marks(audit.leaks, df)


def test_bought_coins_outside_the_skipped_range_are_counted():
    df = rows()
    assert marks(audit.support, df) == ["PASS"]
    df.loc[df["label"] == 1, "coin_age_s"] = 10_000.0
    r = audit.Report("x")
    audit.support(r, df)
    assert r.marks == ["WARN"] and "60 of 60 buys" in r.lines[0]


def test_detail_sources_are_compared_whatever_sources_each_side_has():
    df = rows()
    df["info_source"] = np.where(np.arange(len(df)) % 3 == 0, "launch", np.where(np.arange(len(df)) % 3 == 1, "codex", None))
    r = audit.Report("x")
    audit.details(r, df)  # both sides have launch, codex and none: once a crash
    assert r.marks and "found for" in r.lines[0]
