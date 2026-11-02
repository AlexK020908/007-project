"""Joins what Dune, Codex and the launch list returned into one CSV per wallet, plus a plain-text
report on its gaps and a list of the wallets that most often bought just before it.

Everything here runs on this computer from files already downloaded; it costs nothing to rerun.
"""
import bisect
import csv
import math
import os
import statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from urllib.parse import urlparse

from . import launch_index

WSOL = "So11111111111111111111111111111111111111112"
SYSTEM = "11111111111111111111111111111111"  # how pump.fun's trade log names SOL
HOUR = timedelta(hours=1)
DAY = timedelta(days=1)
CURVE_TOKENS = 793_100_000  # coins the bonding curve sells before the coin graduates
SUPPLY = 1_000_000_000

IDENTITY = ["wallet", "wallet_address", "decision_id", "label", "coin", "t", "t_slot", "t_place_in_block", "sample_rank"]
COIN = [
    "coin_created_at", "coin_age_s", "coin_age_slots", "coin_creator", "coin_name", "coin_ticker",
    "coin_name_len", "coin_ticker_len", "coin_uri", "coin_launch_host", "coin_mayhem", "coin_cashback",
    "coin_create_kind", "coin_quote", "coin_quote_to_sol",
]
TAPE = [
    "tape_trades", "tape_buys", "tape_sells", "tape_sol_in", "tape_sol_out", "tape_buyers",
    "tape_sellers", "tape_traders", "tape_buys_5s", "tape_buys_30s", "tape_sells_30s", "tape_sol_in_5s",
    "tape_sol_in_30s", "tape_sol_out_30s", "tape_buyers_30s", "tape_largest_buy_sol", "tape_price_sol",
    "tape_mcap_sol", "tape_price_first_sol", "tape_price_max_sol", "tape_price_30s_ago_sol", "tape_change_30s",
    "tape_change_since_first", "tape_drawdown_from_max", "tape_secs_since_first_trade",
    "tape_secs_since_last_trade", "tape_curve_tokens_out", "tape_curve_progress", "tape_on_amm",
]
# Amounts Dune returns in the coin's quote token, and their names once turned into SOL.
QUOTE_TO_SOL = {
    "tape_quote_in": "tape_sol_in", "tape_quote_out": "tape_sol_out", "tape_quote_in_5s": "tape_sol_in_5s",
    "tape_quote_in_30s": "tape_sol_in_30s", "tape_quote_out_30s": "tape_sol_out_30s",
    "tape_largest_buy": "tape_largest_buy_sol", "tape_price": "tape_price_sol", "tape_price_first": "tape_price_first_sol",
    "tape_price_max": "tape_price_max_sol", "tape_price_30s_ago": "tape_price_30s_ago_sol",
    "launch_dev_buy": "launch_dev_buy_sol", "launch_quote_in_1s": "launch_sol_in_1s", "launch_quote_in_5s": "launch_sol_in_5s",
    "lead_prev_quote": "lead_prev_sol", "lead_same_block_quote": "lead_same_block_sol", "lead_big_quote": "lead_big_sol",
}
HOLDERS = [
    "holders", "holders_top10_share", "holders_top1_share", "holders_creator_share",
    "holders_60s_ago", "holders_creator_share_60s_ago",
]
LAUNCH = [
    "launch_snipers", "launch_sniper_share", "launch_dev_buy_sol", "launch_buys_1s", "launch_sol_in_1s",
    "launch_buys_5s", "launch_sol_in_5s", "launch_buyers_5s",
]
WHO = [
    "who_known_buyers", "who_known_buyers_30s", "who_known_names", "who_secs_since_known_buy",
    "who_buyers_30s", "who_first_buyers",
]
LEAD = [
    "lead_prev_wallet", "lead_prev_known", "lead_prev_sol", "lead_prev_slots_before", "lead_prev_places_before",
    "lead_same_block_buys", "lead_same_block_sol", "lead_big_wallet", "lead_big_known", "lead_big_sol",
    "lead_big_slots_before", "lead_big_places_before",
]
WAITERS = ["waiters_failed_txs", "waiters_failed_wallets", "waiters_failed_txs_30s", "waiters_secs_since_first_fail"]
CREATOR = [
    "creator_launches_1h", "creator_launches_24h", "creator_launches_7d", "creator_coins_bought_before",
    "creator_prior_coins", "creator_prior_hit_2x", "creator_prior_hit_5x", "creator_prior_completed",
]
TREND = ["trend_same_ticker_1h", "trend_same_ticker_6h", "trend_same_name_6h"]
META = ["meta_similar_1h", "meta_similar_prev_1h", "meta_similar_6h", "meta_age_s", "meta_best_similarity_6h"]
VAMP = ["vamp_rising_similar", "vamp_best_similarity", "vamp_target", "vamp_target_lead_s"]
HABIT = [
    "habit_buys_1h", "habit_buys_24h", "habit_new_coins_1h", "habit_secs_since_last_buy",
    "habit_median_buy_sol_20", "habit_hour_utc", "habit_weekday",
]
INFO = [
    "info_source", "info_found", "info_description", "info_description_len", "info_image_url", "info_twitter",
    "info_twitter_kind", "info_tweet_author", "info_tweet_age_s", "info_tweet_author_bought_before", "info_website", "info_telegram",
]
OWN = [
    "own_first_buy_sol", "own_first_buy_price_sol", "own_buys", "own_sol_in", "own_tokens_in", "own_sells",
    "own_sol_out", "own_tokens_out", "own_sold_share", "own_pnl_sol", "own_return",
    "own_secs_to_first_sell", "own_secs_to_last_sell",
]
AFTER = [
    "after_x_5m", "after_max_x_5m", "after_min_x_5m", "after_x_1h", "after_max_x_1h",
    "after_trades_1h", "after_on_amm_1h",
]
COLUMNS = (IDENTITY + COIN + TAPE + HOLDERS + LAUNCH + WHO + LEAD + WAITERS + CREATOR + TREND + META + VAMP
           + HABIT + INFO + OWN + AFTER)


def read_details(codex_path, launch_path):
    """{mint: details}: the launch details file where it was fetched (as a trader saw it), else Codex
    (as of today). `source` says which."""
    out = {}
    if os.path.exists(codex_path):
        for r in read_csv(codex_path):
            if r.get("found") and r["found"] != "missing":
                out[r["mint"]] = {"source": "codex", "description": r["description"], "image_url": r["image_url"],
                                  "twitter": r["twitter"], "website": r["website"], "telegram": r["telegram"],
                                  "codex_found": r["found"]}
            else:
                out[r["mint"]] = {"source": "", "codex_found": r.get("found", "")}
    if os.path.exists(launch_path):
        for r in read_csv(launch_path):
            if r["status"] == "ok":
                out[r["mint"]] = {"source": "launch", "description": r["description"], "image_url": r["image"],
                                  "twitter": r["twitter"], "website": r["website"], "telegram": r["telegram"],
                                  "codex_found": out.get(r["mint"], {}).get("codex_found", "")}
    return out


def parse_ts(text):
    """Dune writes times like '2026-10-17 12:34:56.789 UTC'."""
    if not text:
        return None
    text = text.replace(" UTC", "").replace("T", " ").rstrip("Z")
    for fmt in ("%Y-%m-%d %H:%M:%S.%f", "%Y-%m-%d %H:%M:%S"):
        try:
            return datetime.strptime(text, fmt).replace(tzinfo=timezone.utc)
        except ValueError:
            pass
    return None


class QuoteRates:
    """What each non-SOL quote token was worth in SOL, by hour (from the prices step)."""

    def __init__(self, paths):
        table = defaultdict(list)
        for path in paths:
            for r in read_csv(path):
                rate = num(r["sol_per_unit"])
                if rate:
                    table[r["mint"]].append((as_int(r["hour"]), rate))
        self.hours, self.rates = {}, {}
        for mint, pairs in table.items():
            pairs.sort()
            self.hours[mint] = [h for h, _ in pairs]
            self.rates[mint] = [v for _, v in pairs]

    def to_sol(self, mint, when):
        """SOL per unit of `mint` at `when` (the latest hour at or before it, else the first known)."""
        if mint in ("", None, WSOL):
            return 1.0
        hours = self.hours.get(mint)
        if not hours:
            return None
        i = bisect.bisect_right(hours, when.timestamp()) - 1
        return self.rates[mint][max(i, 0)]


def as_int(text):
    """Dune's CSV writes whole numbers of a million or more like '4.57876667e+08'. Every digit is
    still there (they're exact below 2^53), so reading them through float gives the number back."""
    return int(float(text)) if text not in ("", None) else None


def num(text):
    try:
        value = float(text)
        return value if math.isfinite(value) else None
    except (TypeError, ValueError):
        return None


def ratio(a, b, minus_one=False):
    if a is None or not b:
        return None
    return a / b - 1 if minus_one else a / b


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def own_trades(trades_path, rates=None):
    """The wallet's trades, each read as a buy or sell of one coin (or 'swap' if no coin is involved).
    q is what was paid or received in the coin's quote token; sol is the same in SOL."""
    out = []
    for r in read_csv(trades_path):
        bought, sold = r["bought"], r["sold"]
        b_created, s_created = parse_ts(r["bought_created_at"]), parse_ts(r["sold_created_at"])
        if not (b_created or s_created or r["project"].startswith("pump")):
            side, coin, quote, created = "swap", "", "", None
        elif sold == WSOL:
            side, coin, quote, created = "buy", bought, WSOL, b_created
        elif bought == WSOL:
            side, coin, quote, created = "sell", sold, WSOL, s_created
        elif b_created and (not s_created or b_created > s_created):
            side, coin, quote, created = "buy", bought, sold, b_created
        elif s_created:
            side, coin, quote, created = "sell", sold, bought, s_created
        else:
            side, coin, quote, created = "swap", "", "", None
        tok = num(r["bought_amount"]) if side == "buy" else num(r["sold_amount"]) if side == "sell" else None
        q = num(r["sold_amount"]) if side == "buy" else num(r["bought_amount"]) if side == "sell" else None
        # Dune shows coins priced in another token as "0 SOL"; pump.fun's log has the real amount.
        log_mint, log_amount = r.get("log_quote_mint") or "", num(r.get("log_quote_amount"))
        if side != "swap" and log_mint and log_amount:
            quote, q = log_mint, log_amount
        when = parse_ts(r["ts"])
        rate = (rates.to_sol(quote, when) if rates else 1.0 if quote == WSOL else None) if side != "swap" else None
        sol = q * rate if q is not None and rate is not None else None
        out.append({
            "ts": parse_ts(r["ts"]), "ord": as_int(r["slot"]) * 100_000 + (as_int(r["tx_index"]) or 0),
            "tx_id": r["tx_id"], "project": r["project"], "side": side, "coin": coin, "quote": quote,
            "created": created, "pump_coin": created is not None, "sol": sol, "tok": tok, "q": q,
        })
    out.sort(key=lambda t: t["ord"])
    return out


def own_outcome(seq, t):
    """What the wallet did with a coin from its first buy (seq[0]) on: its buys, sells, P&L, hold."""
    buys = [x for x in seq if x["side"] == "buy"]
    sells = [x for x in seq if x["side"] == "sell"]
    first = seq[0] if seq and seq[0]["side"] == "buy" else None
    total = lambda xs, k: sum(x[k] or 0 for x in xs)
    sol_in, sol_out = total(buys, "sol"), total(sells, "sol")
    tokens_in, tokens_out = total(buys, "tok"), total(sells, "tok")
    sold_share = ratio(tokens_out, tokens_in)
    return {
        "own_first_buy_sol": first["sol"] if first else None,
        "own_first_buy_price_sol": ratio(first["sol"], first["tok"]) if first else None,
        "own_buys": len(buys), "own_sol_in": sol_in, "own_tokens_in": tokens_in,
        "own_sells": len(sells), "own_sol_out": sol_out, "own_tokens_out": tokens_out,
        "own_sold_share": sold_share,
        "own_pnl_sol": sol_out - sol_in if buys else None,
        "own_return": ratio(sol_out, sol_in, minus_one=True) if sold_share and sold_share >= 0.99 else None,
        "own_secs_to_first_sell": (sells[0]["ts"] - t).total_seconds() if sells else None,
        "own_secs_to_last_sell": (sells[-1]["ts"] - t).total_seconds() if sells else None,
    }


def skip_window_from_trades(trades_path, default=600):
    """Seconds: 95% of the wallet's first buys of pump.fun coins are on coins younger than this."""
    seen, ages = set(), []
    for t in own_trades(trades_path):
        if t["side"] == "buy" and t["pump_coin"] and t["coin"] not in seen:
            seen.add(t["coin"])
            ages.append((t["ts"] - t["created"]).total_seconds())
    if not ages:
        return default
    ages.sort()
    p95 = ages[min(len(ages) - 1, int(0.95 * len(ages)))]
    return int(min(86_400, max(60, math.ceil(p95 / 30) * 30)))


def launch_host(uri):
    if not uri:
        return ""
    if uri.startswith("data:"):
        return "inline"
    return (urlparse(uri).hostname or "").lower()


TWITTER_EPOCH_MS = 1288834974657


def tweet_of(url):
    """(author handle, tweet time) of a tweet URL, from the handle in its path and the time its id
    encodes (a Twitter snowflake: the id's upper bits are milliseconds since 2010-11-04). (None, None)
    for anything else."""
    import re
    m = re.search(r"(?:x\.com|twitter\.com)/([A-Za-z0-9_]{1,30})/status/(\d{15,25})", url or "")
    if not m:
        return None, None
    # A made-up or mangled id can encode a time before the epoch or past any real tweet, which some
    # platforms refuse to turn into a date at all: such a link has an author but no time.
    ms = (int(m.group(2)) >> 22) + TWITTER_EPOCH_MS
    if not TWITTER_EPOCH_MS <= ms <= 4_102_444_800_000:  # 2010-11-04 to 2100-01-01
        return m.group(1), None
    return m.group(1), datetime.fromtimestamp(ms / 1000, tz=timezone.utc)


def twitter_kind(url):
    if not url:
        return ""
    if "/status/" in url:
        return "tweet"
    if "/communities/" in url:
        return "community"
    if "x.com/" in url or "twitter.com/" in url:
        return "profile"
    return "other"


def build(name, address, rows_paths, trades_path, codex_rows, launch_files, rates, similarity, out_dir, window, skip_window, exit_hours,
          known=None, leader_paths=()):
    known = known or {}
    trades = own_trades(trades_path, rates) if trades_path and os.path.exists(trades_path) else []
    by_coin = defaultdict(list)
    for t in trades:
        if t["coin"]:
            by_coin[t["coin"]].append(t)
    coin_buys = [t for t in trades if t["side"] == "buy" and t["pump_coin"]]
    buy_times = [t["ts"] for t in coin_buys]
    sol_buys = [(t["ts"], t["sol"]) for t in coin_buys if t["sol"]]
    sol_buy_times = [ts for ts, _ in sol_buys]

    rows = []
    for path in rows_paths:
        rows.extend(read_csv(path))
    for r in rows:
        r["_t"] = parse_ts(r["t"])
        r["coin_created_at_dt"] = parse_ts(r["coin_created_at"])
    rows.sort(key=lambda r: (r["_t"], r["decision_id"], -int(r["label"]), int(r["sample_rank"] or 0)))

    bought = [r for r in rows if r["label"] == "1"]
    first_buy_times = sorted(r["_t"] for r in bought)
    by_creator = defaultdict(list)
    for r in bought:
        if r["coin_creator"]:  # a blank creator is unknown, not one creator
            by_creator[r["coin_creator"]].append(r["_t"])
    for times in by_creator.values():
        times.sort()
    # The same for the account whose tweet the coin links: has the wallet bought off this
    # author's tweets before? A known author it never bought from is 0, not unknown.
    by_author = defaultdict(list)
    for r in bought:
        author, _ = tweet_of(codex_rows.get(r["coin"], {}).get("twitter", ""))
        if author:
            by_author[author.lower()].append(r["_t"])
    for times in by_author.values():
        times.sort()

    index_rows = [None] * len(rows)
    launch_quote = {}
    if launch_files:
        print(f"    reading the launch list ({len(launch_files)} files)")
        index = launch_index.LaunchIndex(
            launch_files, {r["coin"] for r in rows}, {r["coin_creator"] for r in rows},
            {launch_index.key(r["coin_ticker"]) for r in rows}, {launch_index.key(r["coin_name"]) for r in rows},
            similarity["meta_threshold"], similarity["vamp_threshold"],
        )
        if not index.has_vectors:
            print("    no embeddings yet: meta_ and vamp_ columns stay empty")
        launch_quote = index.quote
        index_rows = index.features([
            {"coin": r["coin"], "coin_creator": r["coin_creator"], "coin_created_at": r["coin_created_at_dt"], "_t": r["_t"],
             "coin_name": r["coin_name"], "coin_ticker": r["coin_ticker"]}
            for r in rows
        ])

    out = []
    for r, from_index in zip(rows, index_rows):
        t = r["_t"]
        price = num(r["tape_price"])  # in the coin's quote token
        # What the coin is priced in: from its trades, else the launch list, else the wallet's own fill.
        quote = r["coin_quote_mint"] or launch_quote.get(r["coin"], "")
        if not quote and r["label"] == "1":
            quote = next((x["quote"] for x in by_coin.get(r["coin"], []) if x["side"] == "buy"), "")
        quote = WSOL if quote == SYSTEM else quote
        to_sol = rates.to_sol(quote, t) if rates else (1.0 if quote in ("", WSOL) else None)
        last_buy = bisect.bisect_left(buy_times, t)
        last_sol = bisect.bisect_left(sol_buy_times, t)
        recent_sizes = [sol for _, sol in sol_buys[max(0, last_sol - 20):last_sol]]
        info = codex_rows.get(r["coin"], {})
        tweet_author, tweet_at = tweet_of(info.get("twitter", ""))
        row = dict(r)
        row.update(from_index or {})
        for in_quote, in_sol in QUOTE_TO_SOL.items():
            value = num(r[in_quote])
            row[in_sol] = value * to_sol if value is not None and to_sol is not None else None
        # After-the-moment prices are compared with the last price before the moment, or with the
        # wallet's own fill when nobody traded before it.
        ref = price
        if r["label"] == "1":
            t_ord = as_int(r["t_ord"])
            seq = [x for x in by_coin.get(r["coin"], []) if x["ord"] >= t_ord and x["ts"] < t + timedelta(hours=exit_hours)]
            row.update(own_outcome(seq, t))
            if ref is None and row["own_first_buy_price_sol"] and to_sol:
                ref = row["own_first_buy_price_sol"] / to_sol
        row.update({
            "wallet": name,
            "wallet_address": address,
            "coin_name_len": len(r["coin_name"] or ""),
            "coin_ticker_len": len(r["coin_ticker"] or ""),
            "coin_launch_host": launch_host(r["coin_uri"]),
            "coin_quote": "SOL" if quote in ("", WSOL) else quote,
            "coin_quote_to_sol": to_sol,
            "lead_prev_known": known.get(r.get("lead_prev_wallet", ""), ""),
            "lead_big_known": known.get(r.get("lead_big_wallet", ""), ""),
            "tape_mcap_sol": row["tape_price_sol"] * SUPPLY if row["tape_price_sol"] is not None else None,
            "tape_change_30s": ratio(price, num(r["tape_price_30s_ago"]), minus_one=True),
            "tape_change_since_first": ratio(price, num(r["tape_price_first"]), minus_one=True),
            "tape_drawdown_from_max": ratio(price, num(r["tape_price_max"]), minus_one=True),
            "tape_curve_progress": min(1.0, max(0.0, (num(r["tape_curve_tokens_out"]) or 0) / CURVE_TOKENS)),
            # A known creator the wallet never bought from is 0, not unknown: None would mark
            # nearly every skipped coin and almost no bought one, and give the answer away.
            "creator_coins_bought_before": (bisect.bisect_left(by_creator[r["coin_creator"]], t) if r["coin_creator"] in by_creator else 0) if r["coin_creator"] else None,
            "habit_buys_1h": last_buy - bisect.bisect_left(buy_times, t - HOUR),
            "habit_buys_24h": last_buy - bisect.bisect_left(buy_times, t - DAY),
            "habit_new_coins_1h": bisect.bisect_left(first_buy_times, t) - bisect.bisect_left(first_buy_times, t - HOUR),
            "habit_secs_since_last_buy": (t - buy_times[last_buy - 1]).total_seconds() if last_buy else None,
            "habit_median_buy_sol_20": statistics.median(recent_sizes) if recent_sizes else None,
            "habit_hour_utc": t.hour,
            "habit_weekday": t.strftime("%a"),
            "info_source": info.get("source", ""),
            "info_found": info.get("codex_found", "not asked"),
            "info_description": info.get("description", ""),
            "info_description_len": len(info.get("description", "")),
            "info_image_url": info.get("image_url", ""),
            "info_twitter": info.get("twitter", ""),
            "info_twitter_kind": twitter_kind(info.get("twitter", "")),
            "info_tweet_author": tweet_author,
            "info_tweet_age_s": round((r["coin_created_at_dt"] - tweet_at).total_seconds(), 1) if tweet_at and r["coin_created_at_dt"] else None,
            "info_tweet_author_bought_before": (bisect.bisect_left(by_author[tweet_author.lower()], t) if tweet_author.lower() in by_author else 0) if tweet_author else None,
            "info_website": info.get("website", ""),
            "info_telegram": info.get("telegram", ""),
            "after_x_5m": ratio(num(r["after_price_5m"]), ref),
            "after_max_x_5m": ratio(num(r["after_max_price_5m"]), ref),
            "after_min_x_5m": ratio(num(r["after_min_price_5m"]), ref),
            "after_x_1h": ratio(num(r["after_price_1h"]), ref),
            "after_max_x_1h": ratio(num(r["after_max_price_1h"]), ref),
        })
        out.append(row)

    os.makedirs(out_dir, exist_ok=True)
    out_csv = os.path.join(out_dir, f"{name}.csv")
    part = out_csv + ".part"
    with open(part, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for row in out:
            writer.writerow({k: _fmt(row.get(k)) for k in COLUMNS})
    os.replace(part, out_csv)

    write_recent_buyers(out, os.path.join(out_dir, f"{name}_recent_buyers.csv"))
    hours_path = os.path.join(out_dir, f"{name}_leader_hours.csv")
    if leader_paths:
        write_copies(leader_paths, known, os.path.join(out_dir, f"{name}_copies.csv"))
        # The same rows hour by hour, for the study's leaders tool (it keeps only training time).
        rows = [r for p in leader_paths for r in read_csv(p)]
        with open(hours_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["hour"])
            writer.writeheader()
            writer.writerows(rows)
    elif os.path.exists(hours_path):
        os.remove(hours_path)
    with open(os.path.join(out_dir, f"{name}_report.txt"), "w", encoding="utf-8") as f:
        f.write(report(name, address, window, skip_window, trades, out))
    return len(out)


def write_recent_buyers(rows, path):
    """Wallets that most often bought in the 30 s before this wallet's buys, against how often they
    were in the 30 s before the coins it skipped. lift above 1: shows up before its buys more than
    chance. Descriptive only: picking features from this list on all weeks would leak the answer."""
    bought = [r for r in rows if r["label"] == "1"]
    skipped = [r for r in rows if r["label"] == "0"]
    before_buys = Counter(w for r in bought for w in set(filter(None, (r["who_buyers_30s"] or "").split("|"))))
    before_skips = Counter(w for r in skipped for w in set(filter(None, (r["who_buyers_30s"] or "").split("|"))))
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["wallet", "before_its_buys", "share_of_its_buys", "before_skipped_coins", "share_of_skipped", "lift"])
        for wallet, n in before_buys.most_common(300):
            share_b = n / max(1, len(bought))
            share_s = before_skips[wallet] / max(1, len(skipped))
            lift = share_b / share_s if share_s else None
            writer.writerow([wallet, n, f"{share_b:.4f}", before_skips[wallet], f"{share_s:.4f}", _fmt(lift)])


def copy_table(leader_rows, known=None):
    """Who the wallet copies, from the leaders step's rows: per leader, its big buys, how many the wallet
    followed, the follow rate against big buys in general (lift), and how close behind it landed. Also
    the follow rate by buy size and by where the buy happened (curve or PumpSwap, priced in SOL or
    another token). Returns (overall, by size and place, leaders sorted by buys followed)."""
    known = known or {}
    sums = defaultdict(lambda: [0, 0, 0.0, 0.0, 0, 0.0])
    for r in leader_rows:
        s = sums[r["leader"]]
        for i, k in enumerate(["big_buys", "followed", "sol", "slots_after_sum", "same_block_follows", "places_after_sum"]):
            s[i] += num(r[k]) or 0
    def entry(leader, s, base):
        rate = s[1] / s[0] if s[0] else None
        return {
            "leader": leader, "known_as": known.get(leader, ""), "big_buys": int(s[0]), "followed": int(s[1]),
            "follow_rate": round(rate, 4) if rate is not None else None,
            "lift": round(rate / base, 2) if rate is not None and base else None,
            "mean_slots_after": round(s[3] / s[1], 2) if s[1] else None,
            "same_block_share": round(s[4] / s[1], 3) if s[1] else None,
            "mean_places_after_same_block": round(s[5] / s[4], 1) if s[4] else None,
        }
    total = sums.get("(all big buys)", [0, 0, 0, 0, 0, 0])
    base = total[1] / total[0] if total[0] else None
    overall = entry("(all big buys)", total, base)
    sizes = [entry(k, v, base) for k, v in sorted(sums.items()) if k.startswith(("(size", "(where"))]
    leaders = sorted((entry(k, v, base) for k, v in sums.items() if not k.startswith("(")),
                     key=lambda e: (-e["followed"], -(e["follow_rate"] or 0)))
    return overall, sizes, leaders


def write_copies(paths, known, path):
    """<name>_copies.csv: who the wallet copied over the whole window. For reading: picking leaders from
    this file and scoring them on the same weeks would leak the answer."""
    rows = [r for p in paths if os.path.exists(p) for r in read_csv(p)]
    overall, sizes, leaders = copy_table(rows, known)
    fields = ["leader", "known_as", "big_buys", "followed", "follow_rate", "lift", "mean_slots_after",
              "same_block_share", "mean_places_after_same_block"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for e in [overall] + sizes + leaders:
            writer.writerow({k: _fmt(v) for k, v in e.items()})


def _fmt(value):
    if value is None:
        return ""
    if isinstance(value, float):
        return f"{value:.10g}"
    return value


def report(name, address, window, skip_window, trades, rows):
    """Plain-language summary of what was found and where the data may be thin."""
    lines = [f"{name} ({address})", f"Window: {window[0]} to {window[1]} (end day not included)", ""]

    trades = [t for t in trades if window[0] <= t["ts"].date().isoformat() < window[1]]
    days = Counter(t["ts"].date().isoformat() for t in trades)
    lines.append(f"Trades Dune has for this wallet: {len(trades)} on {len(days)} days")
    lines.append("  by exchange: " + ", ".join(f"{p} {n}" for p, n in Counter(t["project"] for t in trades).most_common()))
    coin_buys = [t for t in trades if t["side"] == "buy"]
    non_sol = sum(1 for t in coin_buys if t["quote"] != WSOL)
    lines.append(f"  pump.fun coin buys: {len(coin_buys)}, of which priced in a token other than SOL: {non_sol}"
                 f" ({100 * non_sol / max(1, len(coin_buys)):.1f}%)")
    lines.append(f"  swaps with no pump.fun coin in them: {sum(1 for t in trades if t['side'] == 'swap')}")
    start = datetime.fromisoformat(window[0]).date()
    end = datetime.fromisoformat(window[1]).date()
    empty = [d for d in (date.fromordinal(o).isoformat() for o in range(start.toordinal(), end.toordinal())) if d not in days]
    lines.append(f"  days with no trades at all: {len(empty)}" + (f" ({', '.join(empty[:30])}{' ...' if len(empty) > 30 else ''})" if empty else ""))
    lines.append("  trades per day: " + ", ".join(f"{d[5:]} {n}" for d, n in sorted(days.items())))
    lines.append("")

    bought = [r for r in rows if r["label"] == "1"]
    skipped = [r for r in rows if r["label"] == "0"]
    lines.append(f"Rows: {len(bought)} coins bought, {len(skipped)} coins skipped"
                 f" ({len(skipped) / max(1, len(bought)):.1f} per buy)")
    lines.append(f"  a skipped coin had to be launched at most {skip_window} s before the buy")
    no_launch = sum(1 for r in bought if not r["coin_created_at"])
    lines.append(f"  bought coins whose launch wasn't found (older than the launches read, or not pump.fun): {no_launch}")
    first_buyer = sum(1 for r in bought if r["tape_trades"] in ("", "0"))
    lines.append(f"  bought coins with no trade before the wallet's (it was first): {first_buyer}")
    ages = sorted(num(r["coin_age_s"]) for r in bought if num(r["coin_age_s"]) is not None)
    if ages:
        pick = lambda q: ages[min(len(ages) - 1, int(q * len(ages)))]
        lines.append(f"  coin age at the buy, seconds: 10% {pick(.1):.0f}, median {pick(.5):.0f}, 90% {pick(.9):.0f}")
    with_meta = sum(1 for r in rows if r.get("meta_similar_6h") is not None)
    lines.append(f"  rows with name similarity (meta_, vamp_): {with_meta} of {len(rows)}")
    with_waiters = sum(1 for r in bought if r["waiters_failed_txs"] not in ("", "0"))
    lines.append(f"  bought coins with failed buys waiting before the wallet's: {with_waiters}")
    lines.append("")

    sources = Counter(r["info_source"] or "none" for r in rows)
    lines.append(f"Coin details (description, image, links): from the launch file {sources['launch']}, "
                 f"from Codex {sources['codex']}, none {sources['none']} (of {len(rows)} rows)")
    found = [r for r in rows if r["info_source"]]
    if found:
        share = lambda key: 100 * sum(1 for r in found if r[key]) / len(found)
        lines.append(f"  of those, with a description {share('info_description'):.0f}%, an image {share('info_image_url'):.0f}%,"
                     f" Twitter {share('info_twitter'):.0f}%, a website {share('info_website'):.0f}%")
    lines.append("")
    lines.append("Rows less than a day before the window's end have incomplete own_ and after_ columns.")
    return "\n".join(lines) + "\n"
