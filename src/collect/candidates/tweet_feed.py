"""F1 `tweet`, F2 `engagement` and F4b `fomo_feed`, from the trader feeds recorded live.

The archive (social-export.tgz: J7, Uxento and RapidLaunch feeds, Oct 3 to 22, 2026) holds every post
the feeds showed, as they showed it: author, followers, verified type, kind, media, text, and over time
J7's engagement counts; J7 also shows trades made on the FOMO app (mostly public influencers). Only
records seen before a row's moment are used.

- tweet (for a coin linked to a tweet): tw_in_feed, tw_feeds (how many feeds had shown it),
  tw_secs_in_feed, tw_launch_after_feed_s (coin created minus first seen), tw_followers, tw_verified,
  tw_kind, tw_has_image, tw_has_video, tw_text_len, tw_name_in_text (the coin's name or ticker in the post);
- engagement: eng_likes, eng_replies, eng_reposts, eng_quotes, eng_views (last counts before the moment),
  eng_updates (how many count updates by then);
- fomo_feed: fomo_buys, fomo_usd, fomo_traders (FOMO-app trades of the coin shown before the moment),
  fomo_secs_since_last.

Rows before Oct 3 get no values; test with `--since 2026-10-03`.

    python -m collect.candidates.tweet_feed index --archive <path to social-export.tgz>
    python -m collect.candidates.tweet_feed build
"""
import argparse, gzip, io, json, os, pickle, re, tarfile
from collections import defaultdict

import numpy as np
import pandas as pd

from project_paths import DATA_DIR
from .common import humans, rows, write, epochs

INDEX = os.path.join(DATA_DIR, "social", "feed_index.pkl")
SINCE = 1791331200 - 86400  # 2026-10-02: the archive starts on Oct 3
POST_ID = re.compile(r'"postId":"([^"]+)"')
STATUS = re.compile(r"/status(?:es)?/(\d+)")
TWEET = ["tw_in_feed", "tw_feeds", "tw_secs_in_feed", "tw_launch_after_feed_s", "tw_followers", "tw_verified", "tw_kind",
         "tw_has_image", "tw_has_video", "tw_text_len", "tw_name_in_text"]
ENGAGEMENT = ["eng_likes", "eng_replies", "eng_reposts", "eng_quotes", "eng_views", "eng_updates"]
FOMO = ["fomo_buys", "fomo_usd", "fomo_traders", "fomo_secs_since_last"]


def needed():
    posts, coins = set(), set()
    for name in humans():
        df = rows(name, ["info_twitter"])
        df = df[df["t_epoch"] >= SINCE]
        coins |= set(df["coin"])
        posts |= set(df["info_twitter"].astype(str).str.extract(STATUS.pattern)[0].dropna())
    return posts, coins


def lines(archive):
    """Every line of every day file in the archive, in file order."""
    with tarfile.open(archive, "r:gz") as tar:
        for member in tar:
            if not member.isfile() or ".jsonl" not in member.name:
                continue
            raw = tar.extractfile(member)
            stream = gzip.GzipFile(fileobj=raw) if member.name.endswith(".gz") else raw
            print(f"  {member.name}", flush=True)
            for line in io.TextIOWrapper(stream, encoding="utf-8", errors="replace"):
                yield line


def index(archive):
    posts, coins = needed()
    print(f"looking for {len(posts):,} posts and FOMO trades of {len(coins):,} coins", flush=True)
    first = {}                        # post id -> the first record's facts, and when each feed first showed it
    seen = defaultdict(dict)          # post id -> {feed: first ts}
    metrics = defaultdict(list)       # post id -> [(ts, likes, replies, reposts, quotes, views)]
    fomo = defaultdict(list)          # coin -> [(ts, usd, trader)]
    for line in lines(archive):
        m = POST_ID.search(line)
        is_token = '"token":{' in line
        if not (m and m.group(1) in posts) and not is_token:
            continue
        try:
            r = json.loads(line)
        except ValueError:
            continue
        p, ts = r.get("post") or {}, r.get("ts") or 0
        pid = p.get("postId")
        if pid in posts:
            src = r.get("source") or "?"
            seen[pid][src] = min(ts, seen[pid].get(src, ts))
            if pid not in first or ts < first[pid]["ts"]:
                media = {x.get("type") for x in (p.get("media") or []) if isinstance(x, dict)}
                first[pid] = {"ts": ts, "followers": p.get("followers"), "verified": p.get("verified") or "none",
                              "kind": p.get("kind"), "image": int("image" in media), "video": int("video" in media),
                              "text": (p.get("text") or "")[:2000]}
            mt = p.get("metrics")
            if isinstance(mt, dict):
                metrics[pid].append((ts, mt.get("likes"), mt.get("replies"), mt.get("reposts"), mt.get("quotes"), mt.get("views")))
        tok = p.get("token") if is_token else None
        if isinstance(tok, dict) and tok.get("mint") in coins:
            usd = re.sub(r"[^0-9.]", "", str(tok.get("amount") or ""))
            fomo[tok["mint"]].append((ts, float(usd) if usd else np.nan, p.get("handle") or p.get("name") or ""))
    for d in (metrics, fomo):
        for k in d:
            d[k].sort()
    os.makedirs(os.path.dirname(INDEX), exist_ok=True)
    with open(INDEX, "wb") as f:
        pickle.dump({"first": first, "seen": dict(seen), "metrics": dict(metrics), "fomo": dict(fomo)}, f)
    print(f"found {len(first):,} of the posts, {sum(map(len, metrics.values())):,} count updates, "
          f"FOMO trades on {len(fomo):,} coins -> {INDEX}", flush=True)


def name_in(text, name, ticker):
    t = (text or "").lower()
    for word in (name, ticker):
        w = str(word or "").lower().strip()
        if len(w) >= 3 and w in t:
            return 1
    return 0


def build():
    with open(INDEX, "rb") as f:
        ix = pickle.load(f)
    first, seen, metrics, fomo = ix["first"], ix["seen"], ix["metrics"], ix["fomo"]
    for name in humans():
        df = rows(name, ["info_twitter", "coin_name", "coin_ticker", "coin_created_at"])
        created = epochs(df["coin_created_at"].fillna("1970-01-01 00:00:00.000 UTC"))
        pids = df["info_twitter"].astype(str).str.extract(STATUS.pattern)[0]
        tw, eng, fo = [], [], []
        for i, (pid, t, coin) in enumerate(zip(pids, df["t_epoch"], df["coin"])):
            t_ms = int(t) * 1000
            recent = t >= SINCE
            # tweet and engagement
            if not recent or not isinstance(pid, str):
                tw.append([np.nan] * len(TWEET))
                eng.append([np.nan] * len(ENGAGEMENT))
            else:
                feeds = {k: v for k, v in seen.get(pid, {}).items() if v < t_ms}
                f0 = first.get(pid)
                if not feeds or f0 is None or f0["ts"] >= t_ms:
                    tw.append([0] + [np.nan] * (len(TWEET) - 1))
                    eng.append([np.nan] * len(ENGAGEMENT))
                else:
                    t_first = min(feeds.values())
                    tw.append([1, len(feeds), (t_ms - t_first) / 1000, created.iloc[i] - t_first / 1000, f0["followers"],
                               f0["verified"], f0["kind"], f0["image"], f0["video"], len(f0["text"]),
                               name_in(f0["text"], df["coin_name"].iloc[i], df["coin_ticker"].iloc[i])])
                    upd = [m for m in metrics.get(pid, []) if m[0] < t_ms]
                    eng.append(list(upd[-1][1:]) + [len(upd)] if upd else [np.nan] * (len(ENGAGEMENT) - 1) + [0])
            # FOMO-app trades shown in the feed
            if not recent:
                fo.append([np.nan] * len(FOMO))
            else:
                ev = [e for e in fomo.get(coin, []) if e[0] < t_ms]
                fo.append([len(ev), float(np.nansum([e[1] for e in ev])) if ev else 0.0, len({e[2] for e in ev}),
                           (t_ms - ev[-1][0]) / 1000 if ev else np.nan])
        df[TWEET] = pd.DataFrame(tw, index=df.index)
        df[ENGAGEMENT] = pd.DataFrame(eng, index=df.index)
        df[FOMO] = pd.DataFrame(fo, index=df.index)
        write(name, "tweet", df, TWEET)
        write(name, "engagement", df, ENGAGEMENT)
        write(name, "fomo_feed", df, FOMO)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["index", "build"])
    ap.add_argument("--archive", default=r"C:\code\business\work\copytrader\social-export.tgz")
    a = ap.parse_args()
    index(a.archive) if a.step == "index" else build()


if __name__ == "__main__":
    main()
