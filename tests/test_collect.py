"""The collector's pieces that decide what is asked of Dune, what it costs, and what is kept."""
import argparse
import csv
from datetime import datetime, timedelta

import pytest

from collect import chain_gaps, dune, launch_info, run


def test_weeks_are_cut_at_mondays():
    got = list(run.weeks(datetime(2026, 8, 23), datetime(2026, 9, 2)))
    assert got == [(datetime(2026, 8, 23), datetime(2026, 8, 24)), (datetime(2026, 8, 24), datetime(2026, 8, 31)),
                   (datetime(2026, 8, 31), datetime(2026, 9, 2))]


def test_the_leaders_rows_are_by_day_except_on_a_short_window(cfg):
    wallet = {"name": "x", "address": "4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9"}
    long_sql = run.leaders_sql(cfg, wallet, datetime(2026, 8, 24), datetime(2026, 10, 21))
    short_sql = run.leaders_sql(cfg, wallet, datetime(2026, 10, 15), datetime(2026, 10, 19))
    assert "date_trunc('day', b.ts) as hour" in long_sql and "date_trunc('hour', b.ts) as hour" in short_sql
    # The quote-rate join stays hourly either way.
    assert "r.hour = date_trunc('hour', b.ts)" in long_sql


def test_the_trades_are_asked_for_the_window_with_a_day_before_and_the_exit_hours_after(cfg):
    t0, t1 = run.trades_span(cfg, datetime(2026, 8, 24), datetime(2026, 10, 21))
    assert t0 == datetime(2026, 8, 23) and t1 == datetime(2026, 10, 21) + timedelta(hours=cfg["history"]["exit_hours"])
    sql = run.trades_sql(cfg, {"name": "x", "address": "4vw54BmAogeRV3vPKWyFet5yf8DTLcREzdSzx4rw9Ud9"},
                         datetime(2026, 8, 31), datetime(2026, 9, 7))
    assert "timestamp '2026-08-31 00:00:00'" in sql and "timestamp '2026-09-07 00:00:00'" in sql


def test_weekly_parts_are_joined_under_one_header(tmp_path):
    parts = []
    for i, rows in enumerate([[("1", "a")], [], [("2", "b"), ("3", "c")]]):
        p = tmp_path / f"p{i}.csv"
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["ts", "coin"])
            w.writerows(rows)
        parts.append(str(p))
    out = tmp_path / "all.csv"
    run.join_csvs(parts, str(out))
    assert list(csv.reader(open(out, encoding="utf-8"))) == [["ts", "coin"], ["1", "a"], ["2", "b"], ["3", "c"]]


def runner(cfg, monkeypatch, spent_by_wallet=0.0, spent_this_run=0.0):
    args = argparse.Namespace(show_sql=False, force=False)
    r = run.Runner(cfg, {}, args)
    monkeypatch.setattr(run.Runner, "spent", spent_this_run)
    monkeypatch.setattr(run, "credits_logged", lambda wallet: spent_by_wallet)
    monkeypatch.setattr(r, "dune", lambda: pytest.fail("no query may start past a cap"))
    return r


def test_no_query_starts_past_the_runs_cap(cfg, monkeypatch, tmp_path):
    r = runner(cfg, monkeypatch, spent_this_run=cfg["dune"]["max_credits_per_run"])
    with pytest.raises(SystemExit, match="max_credits_per_run"):
        r.query("pairs x", "select 1", str(tmp_path / "x.csv"), "decu")


def test_no_query_starts_past_a_wallets_cap(cfg, monkeypatch, tmp_path):
    r = runner(cfg, monkeypatch, spent_by_wallet=cfg["dune"]["max_credits_per_wallet"])
    with pytest.raises(SystemExit, match="max_credits_per_wallet"):
        r.query("pairs x", "select 1", str(tmp_path / "x.csv"), "decu")


def test_a_downloaded_file_is_never_asked_for_again(cfg, monkeypatch, tmp_path):
    r = runner(cfg, monkeypatch, spent_this_run=10**9)
    done = tmp_path / "x.csv"
    done.write_text("a\n1\n")
    r.query("pairs x", "select 1", str(done), "decu")  # already there: no cap check, no query


def test_dune_side_failures_are_retried_and_sql_errors_are_not(monkeypatch):
    d = dune.Dune("key")
    monkeypatch.setattr(dune.time, "sleep", lambda s: None)
    calls = []

    def flaky(sql, path, timeout):
        calls.append(1)
        if len(calls) < 3:
            raise RuntimeError("Dune execution x ended QUERY_STATE_FAILED: line 46:8: Failed analyzing stored view 'a': "
                               "Error getting snapshot for b")
        return ("x", 5)

    monkeypatch.setattr(d, "_run_to_csv", flaky)
    assert d.run_to_csv("select 1", "x.csv") == ("x", 5) and len(calls) == 3

    calls.clear()

    def broken(sql, path, timeout):
        calls.append(1)
        raise RuntimeError("Dune execution x ended QUERY_STATE_FAILED: line 12:5: Column 'q' cannot be resolved")

    monkeypatch.setattr(d, "_run_to_csv", broken)
    with pytest.raises(RuntimeError, match="cannot be resolved"):
        d.run_to_csv("select 1", "x.csv")
    assert len(calls) == 1


def test_launch_links_are_tried_on_gateways_that_serve_them():
    cid = "Qm" + "a" * 44
    assert [h for h, _ in launch_info.candidates(f"ipfs://{cid}")] == ["pump.mypinata.cloud", "gateway.pinata.cloud"]
    hosts = [h for h, _ in launch_info.candidates(f"https://ipfs.io/ipfs/{cid}")]
    assert "ipfs.io" not in hosts and hosts[0] == "pump.mypinata.cloud"
    assert launch_info.candidates("https://metadata.j7tracker.io/x.json") == [("metadata.j7tracker.io", "https://metadata.j7tracker.io/x.json")]
    assert launch_info.candidates("data:application/json,{}")[0][0] == "inline"


def test_a_missing_file_is_gone_for_good_and_a_busy_host_is_worth_another_try():
    assert not launch_info.retryable("failed: pump.mypinata.cloud 404")
    assert launch_info.retryable("failed: gateway.pinata.cloud resting")
    assert launch_info.retryable("failed: x.io ReadTimeout")


def test_a_resting_host_is_skipped_not_waited_for_and_no_rest_runs_past_five_minutes():
    p = launch_info.Pacer()
    assert p.wait("h") is True
    p.rest("h", 3600)
    assert p.wait("h") is False
    assert p.next_ok["h"] - __import__("time").time() <= launch_info.MAX_REST_S + 1


def tx(logs, pre, post, version=0, when=1_790_000_000):
    bal = lambda owner, mint, amount: {"owner": owner, "mint": mint, "uiTokenAmount": {"uiAmount": amount}}
    return {"version": version, "blockTime": when,
            "meta": {"logMessages": logs,
                     "preTokenBalances": [bal(o, m, a) for o, m, a in pre],
                     "postTokenBalances": [bal(o, m, a) for o, m, a in post]}}


def test_a_missing_transaction_is_read_as_a_buy_or_sell_of_its_coin():
    me, coin = "Wallet1111111111111111111111111111111111111", "Coin11111111111111111111111111111111111pump"
    buy = tx(["Program 6EF8 invoke [2]", "Program log: Instruction: BuyExactSolIn"], [(me, coin, 0)], [(me, coin, 1000)], version=1)
    assert chain_gaps.classify(buy, me) == ("buy", coin, "1", 1_790_000_000)
    sell = tx(["Program log: Instruction: Sell"], [(me, coin, 1000)], [(me, coin, 0)])
    assert chain_gaps.classify(sell, me)[:2] == ("sell", coin)
    other = tx(["Program log: Instruction: ClaimCashback"], [], [])
    assert chain_gaps.classify(other, me)[:2] == ("other", "")
    assert chain_gaps.classify(None, me)[0] == "unreadable"


def test_the_launch_index_never_looks_past_the_moment():
    from collect import qdrant_index
    f = qdrant_index.window_filter(100.0, 200.0, risen_by=200.0, exclude_mint="self")
    window = f.must[0]
    assert window.key == "created_s" and window.range.gte == 100.0 and window.range.lt == 200.0 and window.range.lte is None
    assert {c.key for c in f.should} == {"x5_s", "completed_s"} and all(c.range.lt == 200.0 for c in f.should)
    assert f.must_not[0].match.value == "self"
    assert qdrant_index.point_id("abc") == qdrant_index.point_id("abc") != qdrant_index.point_id("abd")


def test_a_tweet_link_gives_its_author_and_time_and_a_mangled_id_gives_no_time():
    from collect.build import tweet_of
    author, when = tweet_of("https://x.com/someone/status/1792537215300000000")
    assert author == "someone" and when.year == 2024
    assert tweet_of("https://x.com/someone/status/999999999999999999999999") == ("someone", None)
    assert tweet_of("https://x.com/i/communities/123") == (None, None)


class FakeNode:
    """getSignaturesForAddress: `per_page_s` seconds of history per page of 1,000, ending at `now`."""

    def __init__(self, now, per_page_s, start):
        self.now, self.per_page_s, self.start, self.calls = now, per_page_s, start, 0

    def post(self, url, json, timeout):
        before = json["params"][1].get("before")
        top = self.now if before is None else int(before.split("-")[1])
        sigs = [{"signature": f"s-{top - i * self.per_page_s // 1000}", "blockTime": top - i * self.per_page_s // 1000, "err": None}
                for i in range(1000) if top - i * self.per_page_s // 1000 >= self.start]
        self.calls += 1
        r = type("R", (), {"status_code": 200, "raise_for_status": lambda s: None, "json": lambda s, d=sigs: {"result": d}})()
        return r


def test_a_flooded_account_is_given_up_after_five_pages_and_a_normal_one_is_listed(monkeypatch):
    from collect import verify
    monkeypatch.setattr(verify.time, "sleep", lambda s: None)
    flooded = FakeNode(now=1_790_000_000, per_page_s=60, start=1_780_000_000)  # 1,000 transactions a minute
    monkeypatch.setattr(verify, "requests", type("Q", (), {"post": staticmethod(flooded.post)}))
    with pytest.raises(verify.TooBusy):
        verify.rpc_signatures("x", "acc", since=1_785_000_000, until=1_790_000_000)
    assert flooded.calls == 5
    calm = FakeNode(now=1_790_000_000, per_page_s=86_400 * 3, start=1_780_000_000)  # 1,000 every three days
    monkeypatch.setattr(verify, "requests", type("Q", (), {"post": staticmethod(calm.post)}))
    days = verify.rpc_signatures("x", "acc", since=1_785_000_000, until=1_790_000_000)
    assert days and calm.calls < 30
