"""Collects one CSV per wallet. Steps run in order and skip work whose file already exists.

    python -m collect.run --show-sql --wallet decu --last-days 1   # print the Dune queries, run nothing
    python -m collect.run --wallet decu --last-days 1              # a trial: one wallet, yesterday only
    python -m collect.run                                          # every wallet, the whole window
    python -m collect.run --steps codex,build                      # only some steps
    python -m collect.run --steps images,verify                    # the optional steps
    python -m collect.run --force                                  # redo steps whose files exist

Steps, shared by every wallet:
    launches  Dune: every pump.fun launch in the window and the week before, with when each took off.
    prices    Dune: what each token coins are priced in (other than SOL) was worth in SOL, by hour.
    embed     OpenRouter: an embedding of every launch's name, for metas and vamps.
Steps for each wallet:
    trades    Dune: every trade the wallet made in the window.
    rows      Dune: its buys and the coins it skipped, described at that moment (one query per chunk).
    leaders   Dune: every big buy by other wallets, and whether this wallet bought right after (who it copies).
    details   The web: each row coin's launch details file (description, image, links as at launch).
    codex     Codex: description, image and links of every coin in those rows (each coin asked once).
    build     This computer: joins it all into data/final/<name>.csv, <name>_report.txt, <name>_leaders.csv.
Optional, only when named in --steps:
    images    Downloads every row coin's image into data/images/.
    verify    Counts the wallet's trades on a few days straight from the blockchain, against Dune's.
"""
import argparse
import csv
import os
import re
import tomllib

import requests
from datetime import datetime, timedelta, timezone

from . import build
from .codex import Codex, read_cache
from .dune import Dune

from project_paths import CONFIG, DATA_DIR, ENV_FILE, ROOT
SQL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sql")
DATA = DATA_DIR
DEFAULT_STEPS = ["launches", "prices", "embed", "trades", "rows", "leaders", "details", "codex", "build"]
STEPS = DEFAULT_STEPS + ["images", "verify"]
PUMP_PROGRAM = "6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P"
ADDRESS = re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$")
WORD = re.compile(r"^[A-Za-z0-9_-]+$")
# Launches are read from this long before the window, for creators' history and vamps.
LAUNCH_LOOKBACK = timedelta(days=7)
DAY = timedelta(days=1)
# Rows per Dune query; they travel inside the query text, which Dune limits to about 500,000 characters.
FEATURE_BATCH = 2000  # ~130 characters each
PAIRS_BATCH = 1500    # ~75 characters each


def load_env(path):
    env = {}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    key, value = line.split("=", 1)
                    env[key.strip()] = value.strip()
    return env


def ts(moment):
    return f"timestamp '{moment:%Y-%m-%d %H:%M:%S}'"


def day(moment):
    return f"date '{moment:%Y-%m-%d}'"


def month(moment):
    return f"date '{moment:%Y-%m}-01'"


def quoted(names):
    return ", ".join(f"'{n}'" for n in names)


def render(sql_name, values):
    with open(os.path.join(SQL_DIR, sql_name), encoding="utf-8") as f:
        sql = f.read()
    for key, value in values.items():
        sql = sql.replace("{{" + key + "}}", str(value))
    left = re.findall(r"\{\{\w+\}\}", sql)
    if left:
        raise ValueError(f"{sql_name}: no value for {sorted(set(left))}")
    return sql


def launches_sql(cfg, l0, l1):
    d = cfg["dune"]
    scan1 = l1 + timedelta(days=1)  # milestones are followed for a day past the last launch
    return render("launches.sql", {
        "L0": ts(l0), "L1": ts(l1), "SCAN1": ts(scan1),
        "MONTH0": month(l0), "MONTH1": month(scan1), "DATE0": day(l0), "DATE1": day(scan1),
        "PROJECTS": quoted(d["curve_projects"] + d["amm_projects"]),
        "AMM_PROJECTS": quoted(d["amm_projects"]),
        "WSOL": build.WSOL,
    })


def prices_sql(p0, p1):
    return render("quote_prices.sql", {
        "P0": ts(p0), "P1": ts(p1), "WSOL": build.WSOL,
        "MONTH0": month(p0), "MONTH1": month(p1), "DATE0": day(p0), "DATE1": day(p1),
    })


def trades_span(cfg, start, end):
    """The window plus a day before (to tell first buys) and exit_hours after (to follow sells)."""
    now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0, tzinfo=None)
    return start - DAY, min(end + timedelta(hours=cfg["history"]["exit_hours"]), now)


def trades_sql(cfg, wallet, start, end):
    """The wallet's trades in [start, end) exactly; trades_span gives the whole stretch, which the
    collector asks for a week at a time."""
    launches0 = start - timedelta(days=cfg["history"]["launches_days"])
    return render("wallet_trades.sql", {
        "WALLET": wallet["address"], "WSOL": build.WSOL,
        "START": ts(start), "END": ts(end), "LAUNCHES0": ts(launches0),
        "MONTH0": month(start), "MONTH1": month(end), "DATE0": day(start), "DATE1": day(end),
    })


def firsts_and_bought(own, c0, c1, cap, match_age=True):
    """From the wallet's own trades: its first buy of each coin in [c0, c1), as (coin, ord, epoch, window),
    and every coin it bought from a day before the chunk to a day after (never a skipped coin).
    window: how far back skipped coins may have launched. Matched to the bought coin's age (twice its
    age plus 30 s, at most `cap`) so skipped coins are about as young; `cap` when the age is unknown."""
    first = {}
    for t in own:
        if t["side"] == "buy" and t["coin"] and t["coin"] not in first:
            first[t["coin"]] = t
    lo, hi = c0.replace(tzinfo=timezone.utc), c1.replace(tzinfo=timezone.utc)
    firsts = []
    for c, t in first.items():
        if lo <= t["ts"] < hi:
            age = (t["ts"] - t["created"]).total_seconds() if t["created"] else None
            window = cap if age is None or not match_age else int(min(cap, max(30, 2 * age + 30)))
            firsts.append((c, t["ord"], int(t["ts"].timestamp()), int(window)))
    bought = {t["coin"] for t in own if t["side"] == "buy" and t["coin"] and lo - DAY <= t["ts"] < hi + DAY}
    return sorted(firsts, key=lambda f: f[1]), bought


def choose_skipped(pairs, bought, k):
    """Keep every buy, and per buy the first k sampled coins (in their fixed random order) that the
    wallet never bought."""
    out, kept = [], {}
    for r in pairs:
        if r["label"] == "1":
            out.append(r)
        elif r["coin"] not in bought and kept.get(r["decision_id"], 0) < k:
            kept[r["decision_id"]] = kept.get(r["decision_id"], 0) + 1
            out.append(r)
    return out


def sql_text(value):
    """A coin or wallet address as an SQL string, or '' if it isn't one."""
    return f"'{value}'" if value and ADDRESS.match(value) else "''"


def pairs_sql(cfg, c0, c1, firsts, alive=None):
    """firsts: one batch of (coin, ord, epoch, window). alive: a wallet's own alive_seconds, else [sampling]'s."""
    h, s, d = cfg["history"], cfg["sampling"], cfg["dune"]
    alive = alive or s["alive_seconds"]
    longest = max((f[3] for f in firsts), default=60)
    scan0 = c0 - timedelta(seconds=alive + 60)
    launches0 = min(c0 - timedelta(days=h["launches_days"]), c0 - timedelta(seconds=longest + 60))
    return render("pairs.sql", {
        "FIRSTS": ", ".join(f"({sql_text(c)}, {o}, {e}, {w})" for c, o, e, w in firsts) or "('', 0, 0, 60)",
        "C1": ts(c1), "SCAN0": ts(scan0), "LAUNCHES0": ts(launches0),
        "MONTH0": month(scan0), "MONTH1": month(c1), "DATE0": day(scan0), "DATE1": day(c1),
        "PROJECTS": quoted(d["curve_projects"] + d["amm_projects"]),
        "OVERSAMPLE": 3 * s["skipped_per_buy"],
        "ALIVE": int(alive),
        "SEED": s["seed"],
    })


def features_sql(cfg, wallet, batch):
    """batch: (id, pairs row) for up to FEATURE_BATCH rows, in time order."""
    h, d = cfg["history"], cfg["dune"]
    times = [datetime.fromtimestamp(int(r["_epoch"]), timezone.utc).replace(tzinfo=None) for _, r in batch]
    scan0 = min(times) - timedelta(hours=h["coin_hours"])
    t1 = max(times) + timedelta(seconds=1)
    scan1 = t1 + timedelta(hours=1)
    values = ", ".join(
        f"({i}, {sql_text(r['coin'])}, {build.as_int(r['t_ord'])}, {r['_epoch']}, "
        f"{build.as_int(r['coin_created_slot']) if r['coin_created_slot'] else -1}, {sql_text(r['coin_creator'])})"
        for i, r in batch
    )
    return render("features.sql", {
        "PAIRS": values,
        "WSOL": build.WSOL,
        "KNOWN": ", ".join(f"('{k['name']}', '{k['address']}')" for k in cfg["known"]),
        "WALLET": wallet["address"],
        "SCAN0": ts(scan0), "SCAN1": ts(scan1), "T1": ts(t1), "T1_DATE": day(t1),
        "MONTH0": month(scan0), "MONTH1": month(scan1), "DATE0": day(scan0), "DATE1": day(scan1),
        "PROJECTS": quoted(d["curve_projects"] + d["amm_projects"]),
        "AMM_PROJECTS": quoted(d["amm_projects"]),
        "PUMP_PROGRAM": PUMP_PROGRAM,
        "WAITERS": "true" if d.get("waiters", True) else "false",
        "COIN_HOURS": h["coin_hours"],
    })


def pick_launch_files(folder, start, end, expected):
    """Launch-list files covering [start, end): the expected weekly files where they exist, otherwise any
    already downloaded (earlier runs may have split time differently), never two that overlap."""
    import glob
    found = []
    for path in glob.glob(os.path.join(folder, "launches_*.csv")):
        m = re.match(r"launches_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$", os.path.basename(path))
        if m:
            f0, f1 = (datetime.fromisoformat(d) for d in m.groups())
            if f0 < end and f1 > start:
                found.append((f0, f1, path))
    wanted = {c for c, _ in expected}
    found.sort(key=lambda f: (f[0], f[2] not in wanted))
    chosen, covered_to = [], None
    for f0, f1, path in found:
        if covered_to is None or f0 >= covered_to:
            npy = path[:-4] + ".npy"
            chosen.append((path, npy if os.path.exists(npy) else None))
            covered_to = f1
    return chosen


def pick_price_files(folder, start, end):
    """Every exchange-rate file overlapping [start, end). Rates are per hour, so files that overlap
    (from earlier runs split differently) do no harm."""
    import glob
    chosen = []
    for path in sorted(glob.glob(os.path.join(folder, "prices_*.csv"))):
        m = re.match(r"prices_(\d{4}-\d{2}-\d{2})_(\d{4}-\d{2}-\d{2})\.csv$", os.path.basename(path))
        if m:
            f0, f1 = (datetime.fromisoformat(d) for d in m.groups())
            if f0 < end and f1 > start:
                chosen.append(path)
    return chosen


def weeks(start, end):
    """[start, end) cut at every Monday, so the same days always land in the same file and a later,
    longer run reuses what an earlier one downloaded."""
    c0 = start
    while c0 < end:
        c1 = min(c0 - timedelta(days=c0.weekday()) + timedelta(days=7), end)
        yield c0, c1
        c0 = c1


def check_config(cfg):
    for w in cfg["wallets"] + cfg["known"]:
        if not WORD.match(w["name"]) or not ADDRESS.match(w["address"]):
            raise SystemExit(f"experiments/config.toml: bad name or address: {w}")
    if not WORD.match(cfg["sampling"]["seed"]):
        raise SystemExit("experiments/config.toml: the seed may only have letters, digits, - and _")
    for name in cfg["dune"]["curve_projects"] + cfg["dune"]["amm_projects"]:
        if not WORD.match(name):
            raise SystemExit(f"experiments/config.toml: bad project name {name!r}")


RUN_FIELDS = ["at", "wallet", "step", "from", "to", "execution_id", "rows", "credits"]


def log_run(**fields):
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, "runs.csv")
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            header = next(csv.reader(f), [])
        if header != RUN_FIELDS:  # an older log without the credits column: rewrite it once
            with open(path, newline="", encoding="utf-8") as f:
                old = list(csv.DictReader(f))
            with open(path, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=RUN_FIELDS, extrasaction="ignore")
                writer.writeheader()
                writer.writerows(old)
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=RUN_FIELDS, extrasaction="ignore")
        if new:
            writer.writeheader()
        writer.writerow({"at": datetime.now(timezone.utc).isoformat(timespec="seconds"), **fields})


def credits_logged(wallet):
    """Credits the log shows spent on this wallet's queries (runs logged before the column existed count 0)."""
    path = os.path.join(DATA, "runs.csv")
    if not os.path.exists(path):
        return 0.0
    with open(path, newline="", encoding="utf-8") as f:
        return sum(float(r.get("credits") or 0) for r in csv.DictReader(f) if r.get("wallet") == wallet)


def join_csvs(parts, out_path):
    """The parts' rows, in order, under one header, into out_path."""
    header, tmp = None, out_path + ".part"
    with open(tmp, "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        for p in parts:
            with open(p, newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                h = next(reader, None)
                if h is None:
                    continue
                if header is None:
                    header = h
                    writer.writerow(h)
                elif h != header:
                    raise SystemExit(f"{p}: its columns differ from the other weeks'")
                writer.writerows(reader)
    os.replace(tmp, out_path)


class Runner:
    def __init__(self, cfg, env, args):
        self.cfg, self.env, self.args = cfg, env, args
        self._dune = None

    def dune(self):
        self._dune = self._dune or Dune(self.env.get("DUNE_API_KEY"), self.cfg["dune"]["performance"])
        return self._dune

    spent = 0.0  # credits this run, all wallets

    def query(self, label, sql, path, wallet="", span=("", "")):
        """Show, skip or run one Dune query into `path`. Before it runs, the caps in [dune] are checked:
        no query starts once this run, or this wallet over every run, has spent its share."""
        if self.args.show_sql:
            print(f"\n-- {label}\n{sql}")
            return
        if os.path.exists(path) and not self.args.force:
            print(f"  {label}: already downloaded")
            return
        dune_cfg = self.cfg["dune"]
        run_cap, wallet_cap = dune_cfg.get("max_credits_per_run"), dune_cfg.get("max_credits_per_wallet")
        if run_cap and Runner.spent >= run_cap:
            raise SystemExit(f"stopped before {label}: this run has spent {Runner.spent:.0f} credits, the cap is {run_cap} "
                             "([dune].max_credits_per_run). Everything downloaded is kept; raise the cap and run again to go on.")
        if wallet and wallet_cap and credits_logged(wallet) >= wallet_cap:
            raise SystemExit(f"stopped before {label}: {wallet} has spent {credits_logged(wallet):.0f} credits, the cap is "
                             f"{wallet_cap} ([dune].max_credits_per_wallet). Everything downloaded is kept; raise the cap to go on.")
        print(f"  {label}: running on Dune")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        execution_id, n = self.dune().run_to_csv(sql, path)
        credits = self.dune().cost(execution_id) + 2 * os.path.getsize(path) / 1e6  # the run, plus 2 per MB downloaded
        Runner.spent += credits
        log_run(wallet=wallet, step=label.split()[0], **{"from": span[0], "to": span[1]}, execution_id=execution_id, rows=n,
                credits=f"{credits:.2f}")
        print(f"  {label}: {n} rows, {credits:.1f} credits (this run {Runner.spent:.0f})")


def leaders_sql(cfg, wallet, c0, c1):
    c = cfg.get("copytrading", {})
    scan1 = c1 + timedelta(minutes=1)  # a buy just before c1 may be followed just after it
    return render("leaders.sql", {
        "WALLET": wallet["address"], "WSOL": build.WSOL, "SYSTEM": build.SYSTEM,
        "C0": ts(c0), "C1": ts(c1), "SCAN1": ts(scan1),
        "LAUNCHES0": ts(c0 - timedelta(days=cfg["history"]["launches_days"])),
        "MONTH0": month(c0), "MONTH1": month(scan1), "DATE0": day(c0), "DATE1": day(scan1),
        "AMM_PROJECTS": quoted(cfg["dune"]["amm_projects"]),
        "MIN_SOL": float(c.get("min_leader_sol", 0.5)),
        "FOLLOW_SLOTS": int(c.get("follow_slots", 1)),
        # The rows come per leader per bucket of time. The study only needs them as fine as its
        # held-out unit: weeks or days unless the window is under 5 days (then hours). Days cut the
        # download about nine times. The column keeps the name `hour`: it is the bucket's start.
        "BUCKET": "hour" if c1 - c0 < timedelta(days=5) else "day",
    })


def rows_step(runner, cfg, wallet, c0, c1, skip_window, own, folder, rows_path):
    """One chunk's rows: which rows (Dune step 1), each described (Dune step 2, in batches), then
    both joined into rows_<chunk>.csv."""
    span = (f"{c0:%Y-%m-%d}", f"{c1:%Y-%m-%d}")
    tag = f"{span[0]}_{span[1]}"
    show = runner.args.show_sql
    if os.path.exists(rows_path) and not runner.args.force and not show:
        print(f"  rows {span[0]} to {span[1]}: already built")
        return
    firsts, bought = firsts_and_bought(own, c0, c1, skip_window, cfg["sampling"].get("match_age", True))
    if not firsts and not show:
        print(f"  rows {span[0]} to {span[1]}: no first buys")
        open(rows_path, "w").close()
        return
    # Buys travel inside the query, which has a size limit, so they go in batches.
    pairs = []
    for part, k in enumerate(range(0, max(1, len(firsts)), PAIRS_BATCH), 1):
        path = os.path.join(folder, f"pairs_{tag}_{part}.csv")
        runner.query(f"pairs {span[0]} to {span[1]} part {part}",
                     pairs_sql(cfg, c0, c1, firsts[k:k + PAIRS_BATCH], wallet.get("alive_seconds")),
                     path, wallet["name"], span)
        if show:
            break
        pairs.extend(build.read_csv(path))
    if show:
        coin, ord_, epoch, _ = firsts[0] if firsts else ("", 0, int(c0.replace(tzinfo=timezone.utc).timestamp()), 0)
        example = [(0, {"coin": coin, "t_ord": ord_, "_epoch": epoch, "coin_created_slot": "", "coin_creator": ""})]
        runner.query("features (one example row)", features_sql(cfg, wallet, example), "", wallet["name"], span)
        return
    pairs = choose_skipped(pairs, bought, cfg["sampling"]["skipped_per_buy"])
    for r in pairs:
        r["_epoch"] = int(build.parse_ts(r["t"]).timestamp())
    features = {}
    numbered = list(enumerate(pairs))
    for part, k in enumerate(range(0, len(numbered), FEATURE_BATCH), 1):
        path = os.path.join(folder, f"features_{tag}_{part}.csv")
        runner.query(f"features {span[0]} to {span[1]} part {part}", features_sql(cfg, wallet, numbered[k:k + FEATURE_BATCH]),
                     path, wallet["name"], span)
        for r in build.read_csv(path):
            features[int(r["id"])] = r

    feature_fields = [f for f in (next(iter(features.values())).keys() if features else []) if f != "id"]
    pair_fields = [f for f in (pairs[0].keys() if pairs else []) if not f.startswith("_")]
    with open(rows_path + ".part", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=pair_fields + feature_fields, extrasaction="ignore")
        writer.writeheader()
        for i, r in numbered:
            writer.writerow({**r, **features.get(i, {})})
    os.replace(rows_path + ".part", rows_path)
    print(f"  rows {span[0]} to {span[1]}: {len(pairs)} rows ({len(firsts)} buys)")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--wallet", action="append", help="only this wallet (by name); repeat for more")
    parser.add_argument("--last-days", type=int, help="instead of the window in experiments/config.toml, the last N full days")
    parser.add_argument("--steps", default=",".join(DEFAULT_STEPS), help="comma-separated, from: " + ", ".join(STEPS))
    parser.add_argument("--show-sql", action="store_true", help="print the Dune queries and stop; spends nothing")
    parser.add_argument("--force", action="store_true", help="redo steps even if their files exist")
    args = parser.parse_args()

    with open(CONFIG, "rb") as f:
        cfg = tomllib.load(f)
    check_config(cfg)
    env = load_env(ENV_FILE)
    steps = [s.strip() for s in args.steps.split(",") if s.strip()]
    if unknown := set(steps) - set(STEPS):
        raise SystemExit(f"unknown steps: {sorted(unknown)}")
    runner = Runner(cfg, env, args)

    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=None)
    if args.last_days:
        start, end = today - timedelta(days=args.last_days), today
    else:
        start = datetime.fromisoformat(cfg["window"]["start"])
        end = min(datetime.fromisoformat(cfg["window"]["end"]), today)
    window = (f"{start:%Y-%m-%d}", f"{end:%Y-%m-%d}")

    # Shared: every launch from a week before the window to its end, in weekly files.
    launch_files, price_files = [], []
    launch_dir = os.path.join(DATA, "launches")
    for l0, l1 in weeks(start - LAUNCH_LOOKBACK, end):
        span = (f"{l0:%Y-%m-%d}", f"{l1:%Y-%m-%d}")
        csv_path = os.path.join(launch_dir, f"launches_{span[0]}_{span[1]}.csv")
        npy_path = csv_path[:-4] + ".npy"
        prices_path = os.path.join(launch_dir, f"prices_{span[0]}_{span[1]}.csv")
        launch_files.append((csv_path, npy_path))
        price_files.append(prices_path)
        if "launches" in steps:
            runner.query(f"launches {span[0]} to {span[1]}", launches_sql(cfg, l0, l1), csv_path, span=span)
        if "prices" in steps:
            # A day past the chunk's end too, for the wallet's sells after the window.
            runner.query(f"prices {span[0]} to {span[1]}", prices_sql(l0, l1 + DAY if l1 == end else l1), prices_path, span=span)
        if args.show_sql:
            break  # every week's queries are the same apart from their dates
    price_files = pick_price_files(launch_dir, start - LAUNCH_LOOKBACK, end + DAY)
    if "embed" in steps and not args.show_sql:
        from .embed import Embedder
        embedder = None
        for csv_path, npy_path in launch_files:
            if os.path.exists(csv_path) and (args.force or not os.path.exists(npy_path)):
                sim = cfg["similarity"]
                key = env.get("OPENROUTER_API_KEY") if "openrouter" in sim["url"] else env.get("OPENAI_API_KEY")
                embedder = embedder or Embedder(key, sim["url"], sim["model"], sim["dims"])
                print(f"  embed {os.path.basename(csv_path)}")
                print(f"  embed: {embedder.embed_file(csv_path, npy_path)} names")
    launch_files = pick_launch_files(launch_dir, start - LAUNCH_LOOKBACK, end, launch_files)

    wallets = cfg["wallets"]
    if args.wallet:
        wallets = [w for w in wallets if w["name"] in args.wallet]
        if not wallets:
            raise SystemExit(f"no wallet named {args.wallet} in experiments/config.toml")

    codex, codex_short = None, []
    for wallet in wallets:
        name = wallet["name"]
        # A wallet may have its own start and end inside the window: a bot that buys thousands of
        # coins a day needs days where a person needs weeks.
        w_start = datetime.fromisoformat(wallet["start"]) if wallet.get("start") else start
        w_end = min(datetime.fromisoformat(wallet["end"]), end) if wallet.get("end") else end
        if w_start < start or w_end > end or w_start >= w_end:
            raise SystemExit(f"{name}: its start and end must lie inside the window {window[0]} to {window[1]}")
        w_window = (f"{w_start:%Y-%m-%d}", f"{w_end:%Y-%m-%d}")
        print(f"{name}: {w_window[0]} to {w_window[1]}" + (f" ({wallet['kind']})" if wallet.get("kind") else ""))
        folder = os.path.join(DATA, "dune", name)
        trades_path = os.path.join(folder, f"trades_{w_window[0]}_{w_window[1]}.csv")
        span = w_window

        if "trades" in steps:
            # A week at a time, joined into one file: a week that fails costs that week alone.
            if not os.path.exists(trades_path) or args.force or args.show_sql:
                t0, t1 = trades_span(cfg, w_start, w_end)
                parts = []
                for c0, c1 in weeks(t0, t1):
                    part = os.path.join(folder, "trades_weeks", f"trades_{c0:%Y-%m-%d}_{c1:%Y-%m-%d}.csv")
                    runner.query(f"trades for {name} {c0:%Y-%m-%d} to {c1:%Y-%m-%d}", trades_sql(cfg, wallet, c0, c1), part, name, span)
                    parts.append(part)
                    if args.show_sql:
                        break
                if not args.show_sql:
                    join_csvs(parts, trades_path)
                    print(f"  trades for {name}: {len(parts)} weeks joined into {os.path.basename(trades_path)}")

        skip_window = wallet.get("skip_window_seconds")
        if skip_window is None and os.path.exists(trades_path):
            skip_window = build.skip_window_from_trades(trades_path)
        if skip_window is None:
            if not args.show_sql and ("rows" in steps or "build" in steps):
                raise SystemExit(f"{name}: run the trades step first; it sets the skip window")
            skip_window = 600
            print("  (skip window not known yet; 600 s shown)")
        print(f"  skip window: {skip_window} s")

        rates = build.QuoteRates(price_files)
        own = build.own_trades(trades_path, rates) if os.path.exists(trades_path) else []
        rows_paths = []
        for c0, c1 in weeks(w_start, w_end):
            path = os.path.join(folder, f"rows_{c0:%Y-%m-%d}_{c1:%Y-%m-%d}.csv")
            rows_paths.append(path)
            if "rows" in steps:
                rows_step(runner, cfg, wallet, c0, c1, skip_window, own, folder, path)
            if args.show_sql and "rows" in steps:
                break  # every chunk's queries are the same apart from their dates
        # Who it copies: one query over the whole window, so every leader's big buys are all counted.
        leaders_path = os.path.join(folder, f"leaders_{w_window[0]}_{w_window[1]}.csv")
        if "leaders" in steps:
            runner.query(f"leaders {w_window[0]} to {w_window[1]}", leaders_sql(cfg, wallet, w_start, w_end), leaders_path, name, span)
        if args.show_sql:
            continue
        rows_paths = [p for p in rows_paths if os.path.exists(p)]
        codex_path = os.path.join(DATA, "codex_tokens.csv")
        details_path = os.path.join(DATA, "launch_details.csv")

        if "details" in steps and rows_paths:
            from . import launch_info
            uris = {r["coin"]: r["coin_uri"] for path in rows_paths for r in build.read_csv(path) if r.get("coin_uri")}
            launch_info.fetch_missing(uris, details_path)

        if "codex" in steps and rows_paths:
            codex = codex or Codex(env.get("CODEX_API_KEY"), codex_path)
            mints = set()
            for path in rows_paths:
                mints.update(r["coin"] for r in build.read_csv(path))
            try:
                codex.fetch_missing(mints)
            except (requests.HTTPError, RuntimeError) as e:
                # Codex is the fallback for coins whose launch file is gone. When the plan's allowance
                # for the month is used up, the build goes on: those coins have no details until the
                # codex step is run again (it looks up only what is missing) and the wallet rebuilt.
                body = getattr(getattr(e, "response", None), "text", "") or str(e)
                if "usage limit" not in body and "403" not in str(e):
                    raise
                print(f"  Codex: refused ({body[:160].strip()}); building without the coins it has not looked up yet."
                      f" Run --steps codex,build for {name} once the plan allows again.")
                codex_short.append(name)

        if "images" in steps and rows_paths:
            from .images import download
            cached = read_cache(codex_path)
            coins = {r["coin"] for path in rows_paths for r in build.read_csv(path)}
            download({m: cached[m].get("image_url", "") for m in coins if m in cached}, os.path.join(DATA, "images"))

        if "verify" in steps and os.path.exists(trades_path):
            from .verify import verify
            print("  verify: counting trades on the blockchain")
            print(verify(name, wallet["address"], build.own_trades(trades_path, rates), cfg["verify"]["sample_days"],
                         env.get("RPC_URL"), os.path.join(DATA, "final", f"{name}_verify.txt")))

        if "build" in steps and rows_paths:
            n = build.build(
                name, wallet["address"], rows_paths, trades_path, build.read_details(codex_path, details_path), launch_files, rates,
                cfg["similarity"], os.path.join(DATA, "final"), w_window, skip_window, cfg["history"]["exit_hours"],
                {k["address"]: k["name"] for k in cfg["known"]}, [leaders_path] if os.path.exists(leaders_path) else [],
            )
            print(f"  build: {n} rows -> data/final/{name}.csv")


if __name__ == "__main__":
    main()
