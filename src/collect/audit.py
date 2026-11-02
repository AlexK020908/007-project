"""Checks that a wallet's collected data is sound before anything is learned from it. For each wallet
with a final file it writes data/final/<name>_audit.md, every check marked PASS, WARN or FAIL:

- coverage: Dune's copy of the wallet's trades against the chain, day by day (from the verify step);
  the first buys in its trades against the buys in its rows;
- structure: one bought coin per moment, the skipped coins around it, no repeated rows;
- the moment: the wallet itself is never among the buyers counted before its own buy;
- labels: skipped coins the wallet went on to buy soon after;
- age matching: skipped coins as young as the bought one;
- leaks: a feature filled in far more often for bought coins than skipped ones (or the reverse),
  and features that alone sort bought from skipped almost perfectly;
- coin details found as often for bought coins as for skipped ones;
- quotes: coins priced in another token than SOL, and whether their amounts were turned into SOL;
- values out of range: holder shares above 1, negative amounts.

    python -m collect.audit [--wallet name ...]
"""
import argparse, os, re, sys, tomllib
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from project_paths import CONFIG, DATA_DIR, ENV_FILE, ROOT
sys.path.insert(0, ROOT)
from study import data as study_data  # noqa: E402
from project_paths import child_env

FINAL = os.path.join(DATA_DIR, "final")
DUNE = os.path.join(DATA_DIR, "dune")
WSOL = "So11111111111111111111111111111111111111112"
NULL_GAP_WARN = 0.15     # a feature filled in this much more often for one side is worth a look
NULL_GAP_FAIL = 0.40
SOLO_AUC_WARN = 0.98     # one column alone sorting bought from skipped this well is suspicious
SOON_S = 300             # a skipped coin bought within this many seconds after the moment
# Columns that are empty when nothing of their kind happened (COLUMNS.md): no buy in the 2 s before,
# no bots waiting, no tweet or other link, no known wallet in, no buyer in the 30 s before. A wallet
# that buys busy, tweeted coins has them filled more often by its behaviour, so a gap in how often
# they are filled is not a leak. Each one's emptiness is checked against its own count instead.
# Any other column filled more often on one side is: the old `creator_coins_bought_before` bug was
# a count left empty instead of 0 for skipped coins.
EVENT_PREFIXES = ("lead_big_", "lead_prev_places_before", "lead_prev_known", "waiters_secs_since_first_fail",
                  "info_tweet_", "info_twitter", "info_website", "info_telegram", "info_description",
                  "who_buyers_30s", "who_first_buyers", "who_known_names", "who_secs_since_known_buy",
                  "vamp_target", "vamp_",
                  "tape_price_30s_ago", "tape_change_30s")  # no price 30 s ago for a coin that had not traded by then


def config():
    with open(CONFIG, "rb") as f:
        return tomllib.load(f)


def window_of(cfg, w):
    start = datetime.fromisoformat(w.get("start") or cfg["window"]["start"])
    end = datetime.fromisoformat(w.get("end") or cfg["window"]["end"])
    return start, end


class Report:
    def __init__(self, name):
        self.name, self.lines, self.marks = name, [], []

    def check(self, mark, title, detail=""):
        self.marks.append(mark)
        self.lines.append(f"- **{mark}** {title}" + (f": {detail}" if detail else ""))

    def note(self, text):
        self.lines.append(f"  - {text}")

    def head(self, text):
        self.lines += ["", f"## {text}", ""]

    def verdict(self):
        return "FAIL" if "FAIL" in self.marks else "WARN" if "WARN" in self.marks else "PASS"


def coverage(r, name):
    path = os.path.join(FINAL, f"{name}_verify.txt")
    if not os.path.exists(path):
        r.check("WARN", "Dune against the chain", "not checked yet (run `collect.run --wallet %s --steps verify`)" % name)
    else:
        text = open(path, encoding="utf-8").read()
        total = re.search(r"^total\s+(\d+)\s+(\d+)", text, re.M)
        low = re.search(r"days under 95%[^:]*: (\d+)", text)
        if "not checked against the chain" in text:
            r.check("WARN", "Dune against the chain", text.strip().split(": ", 1)[-1])
        elif not total or "in_dune" not in text:
            r.check("WARN", "Dune against the chain", "an older count-based check; run the verify step again")
        else:
            chain, have = int(total.group(1)), int(total.group(2))
            share = have / chain if chain else 0
            r.check("PASS" if share >= 0.98 else "WARN" if share >= 0.90 else "FAIL", "Dune against the chain",
                    f"Dune has {have:,} of the {chain:,} transactions the chain lists for the wallet ({share:.1%}); "
                    f"{low.group(1) if low else '?'} days under 95%")
    path = os.path.join(FINAL, f"{name}_chain_gaps.txt")
    if not os.path.exists(path):
        r.check("WARN", "what the missing transactions do to the rows", f"not checked yet (run `collect.chain_gaps --wallet {name}`)")
        return
    text = open(path, encoding="utf-8").read()
    m = re.search(r"([\d.]+)% missing, ([\d.]+)% at the wrong", text)
    if not m:
        r.check("WARN", "what the missing transactions do to the rows", text.strip().split(": ", 1)[-1] or "no tally")
        return
    miss, wrong = float(m.group(1)), float(m.group(2))
    worst = miss + wrong
    r.check("PASS" if worst <= 2 else "WARN" if worst <= 5 else "FAIL", "what the missing transactions do to the rows",
            f"{miss:.1f}% of its first buys are missing from Dune altogether, {wrong:.1f}% are recorded at a later buy than the first")
    weeks = re.search(r"^affected coins by week \(Monday\): (.*)$", text, re.M)
    if weeks and weeks.group(1):
        r.note("by week: " + weeks.group(1))


def first_buys(r, name, w, cfg, df):
    """Distinct new pump.fun coins the wallet first bought in its window, from its trades file, against
    the moments in its rows."""
    start, end = window_of(cfg, w)
    path = os.path.join(DUNE, name, f"trades_{start:%Y-%m-%d}_{end:%Y-%m-%d}.csv")
    if not os.path.exists(path):
        r.check("WARN", "first buys against rows", "no trades file for the window")
        return
    t = pd.read_csv(path, usecols=["ts", "project", "bought", "sold", "bought_created_at"], low_memory=False)
    t["ts"] = pd.to_datetime(t["ts"].str.replace(" UTC", "", regex=False))
    t = t[t["project"].isin(cfg["dune"]["curve_projects"] + cfg["dune"]["amm_projects"]) & (t["bought"] != WSOL)]
    first = t.sort_values("ts").groupby("bought").first()
    first = first[(first["ts"] >= start) & (first["ts"] < end)]
    launched = first["bought_created_at"].notna() & (first["bought_created_at"] != "")
    buys = int(df["label"].sum())
    expected = len(first)
    gap = (expected - buys) / expected if expected else 0
    mark = "PASS" if abs(gap) <= 0.03 else "WARN" if abs(gap) <= 0.10 else "FAIL"
    r.check(mark, "first buys against rows", f"{expected:,} coins first bought in the window by its pump.fun and PumpSwap trades; "
            f"{buys:,} bought rows ({gap:+.1%} missing)")
    r.note(f"{int((~launched).sum()):,} of those coins had no launch time in its trades (older coins, other launchpads); the build looks them up in the launch lists")


def structure(r, df):
    per = df.groupby("decision_id")["label"].agg(["sum", "size"])
    bad = per[per["sum"] != 1]
    r.check("PASS" if bad.empty else "FAIL", "one bought coin per moment",
            "every moment" if bad.empty else f"{len(bad)} moments with {sorted(bad['sum'].unique())} bought coins")
    skips = per["size"] - 1
    thin = (skips < 3).mean()
    r.check("PASS" if thin < 0.10 else "WARN", "skipped coins per moment",
            f"median {skips.median():.0f}, {thin:.0%} of moments with under 3 (a quiet market or a bot's young coins)")
    dup = df.duplicated(["decision_id", "coin"]).sum()
    r.check("PASS" if dup == 0 else "FAIL", "no repeated rows", f"{dup} repeated (moment, coin) pairs" if dup else "")


def moment(r, df, address):
    buys = df[df["label"] == 1]
    found = {}
    for col in ("who_buyers_30s", "who_first_buyers", "lead_prev_wallet", "lead_big_wallet"):
        if col in buys:
            found[col] = int(buys[col].fillna("").astype(str).str.contains(address, regex=False).sum())
    total = sum(found.values())
    r.check("PASS" if total == 0 else "FAIL", "the wallet is never among the buyers before its own buy",
            "" if total == 0 else ", ".join(f"{k} {v}" for k, v in found.items() if v))


def labels(r, df):
    """Skipped coins the wallet bought later: a coin skipped at one moment and bought at the next. Not
    wrong (it was not bought then), but a lot of them blurs what a skip means."""
    bought_at = df[df["label"] == 1].groupby("coin")["t"].min()
    skips = df[df["label"] == 0]
    later = skips["coin"].map(bought_at)
    soon = ((later - skips["t"]).dt.total_seconds().between(0, SOON_S, inclusive="right")).mean()
    ever = (later > skips["t"]).mean()
    r.check("PASS" if soon < 0.02 else "WARN", "skipped coins it bought soon after",
            f"{soon:.1%} of skipped rows were bought within {SOON_S // 60} min, {ever:.1%} at any later moment")


def ages(r, df):
    a = df.pivot_table(index="decision_id", columns="label", values="coin_age_s", aggfunc="median")
    if 0 not in a or 1 not in a:
        r.check("WARN", "age matching", "no ages")
        return
    ratio = (a[0] + 30) / (a[1] + 30)
    r.check("PASS" if 0.4 <= ratio.median() <= 2.5 else "WARN", "skipped coins as young as the bought one",
            f"median age bought {a[1].median():.0f} s, skipped {a[0].median():.0f} s; median ratio {ratio.median():.2f}")
    if ratio.median() < 0.4:
        r.note("by design: a skipped coin may be launched up to twice the bought coin's age (plus 30 s) before the moment, "
               "and young coins far outnumber old ones, so a wallet that buys older coins is compared mostly with younger "
               "ones. Coin age and what goes with it (price, survival) then separate bought from skipped partly by "
               "construction; say so when reading its rules")


def support(r, df):
    """Bought coins no skipped coin could resemble: the study sets their moments aside."""
    age = pd.to_numeric(df["coin_age_s"], errors="coerce")
    cap = age[df["label"] == 0].max()
    bought = df["label"] == 1
    unknown, older = int((bought & age.isna()).sum()), int((bought & (age > cap)).sum())
    trades = pd.to_numeric(df["tape_trades"], errors="coerce").fillna(0)
    quiet = pd.to_numeric(df["tape_secs_since_last_trade"], errors="coerce")
    qcap = quiet[df["label"] == 0].max()
    first = int((bought & (trades == 0)).sum())
    still = int((bought & (trades > 0) & (quiet.isna() | (quiet > qcap))).sum())
    keep, aside, moments, _ = study_data.comparable(df)
    share = aside / max(1, moments)
    r.check("PASS" if share <= 0.05 else "WARN", "bought coins inside the range skipped coins are drawn from",
            f"{aside} of {moments} buys ({share:.1%}) are set aside by the study: {unknown} with no launch on record, "
            f"{older} older than the oldest skipped coin ({cap:.0f} s), {first} with no trade before its buy, "
            f"{still} quiet for longer than any skipped coin ({qcap:.0f} s); some fall under more than one")


def leaks(r, df):
    cols = study_data.feature_columns(df)
    buys, skips = df[df["label"] == 1], df[df["label"] == 0]
    gaps = []
    for c in cols:
        g = buys[c].notna().mean() - skips[c].notna().mean()
        if abs(g) >= NULL_GAP_WARN:
            gaps.append((abs(g), c, buys[c].notna().mean(), skips[c].notna().mean()))
    gaps.sort(reverse=True)
    event = [x for x in gaps if x[1].startswith(EVENT_PREFIXES)]
    other = [x for x in gaps if not x[1].startswith(EVENT_PREFIXES)]
    worst = other[0][0] if other else 0
    r.check("PASS" if not other else "FAIL" if worst >= NULL_GAP_FAIL else "WARN",
            "values filled in as often for bought coins as for skipped ones",
            f"{len(other)} columns differ by {NULL_GAP_WARN:.0%} or more" if other
            else f"every column within {NULL_GAP_WARN:.0%}, apart from {len(event)} that are empty when nothing of their kind happened")
    for g, c, b, s in other[:8]:
        r.note(f"`{c}`: filled for {b:.0%} of bought coins, {s:.0%} of skipped")
    if event:
        r.note("filled more often for bought coins because of what it buys: " + ", ".join(f"`{c}` {b:.0%}/{s:.0%}" for g, c, b, s in event[:10]))
    # Those event columns must be empty exactly when their count says nothing happened.
    bad = {}
    if {"waiters_secs_since_first_fail", "waiters_failed_txs"} <= set(df.columns):
        n = pd.to_numeric(df["waiters_failed_txs"], errors="coerce")
        bad["waiters"] = int((df["waiters_secs_since_first_fail"].isna() != (n.fillna(0) == 0)).sum())
    if {"info_tweet_author", "info_twitter_kind"} <= set(df.columns):
        bad["tweet author"] = int((df["info_tweet_author"].notna() & (df["info_twitter_kind"] != "tweet")).sum())
    if {"info_twitter_kind", "info_twitter"} <= set(df.columns):
        bad["twitter kind"] = int((df["info_twitter_kind"].notna() != df["info_twitter"].fillna("").astype(str).str.len().gt(0)).sum())
    if {"tape_price_30s_ago_sol", "coin_age_s"} <= set(df.columns):
        age = pd.to_numeric(df["coin_age_s"], errors="coerce")
        bad["price 30 s ago for a coin younger than 30 s"] = int((df["tape_price_30s_ago_sol"].notna() & (age < 29)).sum())
    n_bad = sum(bad.values())
    r.check("PASS" if n_bad == 0 else "FAIL", "empty means nothing happened",
            ", ".join(f"{k} {v}" for k, v in bad.items()) if n_bad else "the waiting-bot, tweet, link and 30-seconds-ago columns agree with their counts")
    if "info_source" in df and "info_twitter_kind" in df:
        lf = df[df["info_source"] == "launch"]
        b, s = lf[lf["label"] == 1]["info_twitter_kind"].notna().mean(), lf[lf["label"] == 0]["info_twitter_kind"].notna().mean()
        r.note(f"within coins whose details came from the launch file alone, a Twitter link: bought {b:.0%}, skipped {s:.0%}")
    y = df["label"].to_numpy()
    solo = []
    for c in cols:
        x = pd.to_numeric(df[c], errors="coerce").replace([np.inf, -np.inf], np.nan)
        if x.notna().sum() < 100 or x.nunique() < 2:
            continue
        auc = roc_auc_score(y, x.fillna(x.min() - 1).to_numpy())
        auc = max(auc, 1 - auc)
        if auc >= SOLO_AUC_WARN:
            solo.append((auc, c))
    solo.sort(reverse=True)
    r.check("PASS" if not solo else "WARN", "no single feature sorts bought from skipped almost perfectly",
            "" if not solo else ", ".join(f"`{c}` {a:.3f}" for a, c in solo[:6]))


def details(r, df):
    if "info_source" not in df:
        return
    # A table of label by source, the same shape whatever sources each side has.
    src = pd.crosstab(df["label"], df["info_source"].fillna("").replace("", "none"), normalize="index")
    share = lambda lab, source: float(src.at[lab, source]) if lab in src.index and source in src.columns else 0.0
    found = {lab: 1 - share(lab, "none") for lab in (0, 1)}
    launch = {lab: share(lab, "launch") for lab in (0, 1)}
    gap = max(abs(found[1] - found[0]), abs(launch[1] - launch[0]))
    r.check("PASS" if gap < 0.10 else "WARN", "coin details from the same sources for bought and skipped coins",
            f"found for {found[1]:.0%} of bought, {found[0]:.0%} of skipped; from the launch file {launch[1]:.0%} / {launch[0]:.0%}, "
            "the rest from Codex")
    if gap >= 0.10:
        r.note("Codex answers as of today, not at launch. Its links were checked against the launch files on 479 of decu's coins "
               "on 2026-10-19 and none were newer; the launch-tool hosts that delete old files (J7, Uxento) are why more bought coins need it")


def quotes(r, df):
    if "coin_quote" not in df:
        return
    buys = df[df["label"] == 1]
    other = buys["coin_quote"].fillna("SOL") != "SOL"
    unconverted = (other & buys["coin_quote_to_sol"].isna()).sum() if "coin_quote_to_sol" in buys else 0
    r.check("PASS" if unconverted <= 0.02 * max(1, other.sum()) else "WARN", "coins priced in another token",
            f"{other.mean():.1%} of bought coins; {unconverted} of them with no rate to SOL")


def ranges(r, df):
    shares = [c for c in df.columns if c.startswith("holders_") and c.endswith("share") and "60s" not in c]
    over = {c: int((pd.to_numeric(df[c], errors="coerce") > 1.0001).sum()) for c in shares}
    n = sum(over.values())
    r.check("PASS" if n == 0 else "WARN", "holder shares at most 1",
            "" if n == 0 else ", ".join(f"`{c}` {v}" for c, v in over.items() if v) + f" rows of {len(df):,}")
    sol = [c for c in df.columns if c.startswith("tape_sol") or c.endswith("_sol") and not c.startswith(("own_", "after_"))]
    neg = {c: int((pd.to_numeric(df[c], errors="coerce") < -1e-9).sum()) for c in sol}
    n = sum(neg.values())
    r.check("PASS" if n == 0 else "WARN", "no negative SOL amounts", "" if n == 0 else ", ".join(f"`{c}` {v}" for c, v in neg.items() if v))


def audit(name, w, cfg):
    path = os.path.join(FINAL, f"{name}.csv")
    df = study_data.load(path)
    df["t"] = df["t"].dt.tz_localize(None)
    r = Report(name)
    start, end = window_of(cfg, w)
    r.lines += [f"# Data audit: {name} ({w.get('kind', '?')})", "",
                f"`{w['address']}`, {start:%Y-%m-%d} to {end:%Y-%m-%d}: {len(df):,} rows, "
                f"{df['decision_id'].nunique():,} moments, {int(df['label'].sum()):,} bought coins"]
    r.head("Coverage")
    coverage(r, name)
    first_buys(r, name, w, cfg, df)
    r.head("Rows")
    structure(r, df)
    moment(r, df, w["address"])
    labels(r, df)
    ages(r, df)
    support(r, df)
    r.head("Leaks")
    # On the moments the study keeps: a set-aside buy (say, the wallet bought first, so nothing traded
    # before it) has empty columns no skipped coin can have, and the study never sees it.
    kept = df[study_data.comparable(df)[0]]
    r.note(f"checked on the {kept['decision_id'].nunique():,} moments the study keeps")
    leaks(r, kept)
    details(r, kept)
    r.head("Values")
    quotes(r, df)
    ranges(r, df)
    r.lines.insert(1, f"\n**Verdict: {r.verdict()}** ({r.marks.count('PASS')} pass, {r.marks.count('WARN')} warn, {r.marks.count('FAIL')} fail)")
    out = os.path.join(FINAL, f"{name}_audit.md")
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(r.lines) + "\n")
    return r, out


def show(name, r, out):
    print(f"{name:8} {r.verdict():4}  -> {out}", flush=True)
    for line in r.lines:
        if line.startswith("- **WARN**") or line.startswith("- **FAIL**"):
            print("    " + line[2:], flush=True)


def chain_checks(name):
    """The chain check and the tally of what Dune lacks, which the audit reads."""
    import subprocess
    for args in (["-m", "collect.run", "--wallet", name, "--steps", "verify"], ["-m", "collect.chain_gaps", "--wallet", name]):
        code = subprocess.run([sys.executable, "-u", *args], cwd=ROOT, env=child_env()).returncode
        if code:
            print(f"{name}: {' '.join(args[1:3])} failed (exit {code})", flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--wallet", action="append", help="default: every wallet with a final file")
    ap.add_argument("--chain", action="store_true", help="run the chain check and the gap tally first")
    ap.add_argument("--watch", action="store_true",
                    help="keep looking: each wallet whose final file is newer than its audit gets the chain checks and an audit")
    ap.add_argument("--hours", type=float, default=48.0)
    a = ap.parse_args()
    import time
    deadline = time.time() + a.hours * 3600
    while True:
        cfg = config()
        wallets = [w for w in cfg["wallets"] if (not a.wallet or w["name"] in a.wallet)
                   and os.path.exists(os.path.join(FINAL, f"{w['name']}.csv"))]
        did = False
        for w in wallets:
            name = w["name"]
            final, report = os.path.join(FINAL, f"{name}.csv"), os.path.join(FINAL, f"{name}_audit.md")
            if a.watch and (time.time() - os.path.getmtime(final) < 90
                            or (os.path.exists(report) and os.path.getmtime(report) > os.path.getmtime(final))):
                continue
            if a.chain or a.watch:
                chain_checks(name)
            r, out = audit(name, w, cfg)
            show(name, r, out)
            did = True
        if not a.watch or time.time() > deadline:
            break
        if not did:
            time.sleep(300)


if __name__ == "__main__":
    main()
