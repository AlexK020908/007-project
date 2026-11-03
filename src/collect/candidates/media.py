"""F9 `image` and F10 `website`: the coin's image and its website, for the slow traders first (both
fetches are slow; DEFAULT wallets).

image (each coin's image from its details, through the same gateways and per-host pacing as the launch
details): img_found, img_animated, img_width, img_height, img_colorfulness, img_brightness, and
img_dup_before (other coins in the fetched set with the same perceptual hash, launched before this one).

website: site_kind (none, social, platform, free_host, own), site_domain_age_days (for an own domain:
days from its registration, in the public RDAP records, to the coin's launch; empty if registered after),
site_domain_coins_before (other coins with the same site domain at the wallet's earlier moments:
templated sites). website_age: the first two only; website_kind: site_kind only.

    python -m collect.candidates.media images [--wallet ...]
    python -m collect.candidates.media domains [--wallet ...]
    python -m collect.candidates.media build [--wallet ...] [--sets website,website_age,website_kind]
"""
import argparse, csv, io, json, os, threading, time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from itertools import groupby
from urllib.parse import urlparse

import numpy as np
import pandas as pd
import requests

from project_paths import DATA_DIR
from collect.launch_info import Pacer, candidates
from .common import epochs, rows, write

DEFAULT = ["tried", "sneakky", "5yrg"]
FOLDER = os.path.join(DATA_DIR, "candidates", "images")
IMG_INDEX = os.path.join(FOLDER, "index.csv")
RDAP = os.path.join(DATA_DIR, "candidates", "rdap.jsonl")
MAX_BYTES = 3_000_000
SOCIAL = {"x.com", "twitter.com", "instagram.com", "tiktok.com", "youtube.com", "youtu.be", "reddit.com", "t.me", "telegram.me",
          "discord.gg", "discord.com", "facebook.com", "threads.net", "linkedin.com", "twitch.tv", "kick.com", "truthsocial.com"}
PLATFORM = {"pump.fun", "axiom.trade", "dexscreener.com", "github.com", "t.co", "linktr.ee", "medium.com", "google.com",
            "docs.google.com", "gitbook.io", "bit.ly", "gmgn.ai", "birdeye.so", "solscan.io", "wikipedia.org", "en.wikipedia.org"}
FREE_HOSTS = ("vercel.app", "netlify.app", "github.io", "carrd.co", "wixsite.com", "webflow.io", "pages.dev", "framer.website",
              "framer.ai", "replit.app", "glitch.me", "godaddysites.com", "square.site", "canva.site", "notion.site", "blogspot.com",
              "wordpress.com", "weebly.com", "lovable.app", "onrender.com", "herokuapp.com", "fly.dev", "my.canva.site", "web.app",
              "firebaseapp.com", "surge.sh", "neocities.org", "mystrikingly.com", "wix.com", "bolt.host")
TWO_PART = {"co.uk", "com.au", "co.jp", "com.br", "co.in", "co.kr", "com.cn", "org.uk", "com.tr", "com.mx"}
# the sets build can write; website_age and website_kind leave columns out, to tell which one helps
SETS = {"image": ["img_found", "img_animated", "img_width", "img_height", "img_colorfulness", "img_brightness", "img_dup_before"],
        "website": ["site_kind", "site_domain_age_days", "site_domain_coins_before"],
        "website_age": ["site_kind", "site_domain_age_days"],
        "website_kind": ["site_kind"]}


# ---------------------------------------------------------------- images
def fetch_images(names):
    os.makedirs(FOLDER, exist_ok=True)
    done = set(pd.read_csv(IMG_INDEX)["mint"]) if os.path.exists(IMG_INDEX) else set()
    urls = {}
    for n in names:
        df = rows(n, ["info_image_url"]).dropna(subset=["info_image_url"])
        urls.update(dict(zip(df["coin"], df["info_image_url"])))
    todo = [(m, u) for m, u in sorted(urls.items()) if m not in done]
    print(f"{len(todo):,} images to fetch ({len(done):,} done)", flush=True)
    pacer, lock, http = Pacer(), threading.Lock(), requests.Session()
    new = not os.path.exists(IMG_INDEX)
    f = open(IMG_INDEX, "a", newline="", encoding="utf-8")
    w = csv.DictWriter(f, fieldnames=["mint", "file", "status"])
    if new:
        w.writeheader()
    count = [0]

    def one(item):
        mint, url = item
        status, name = "no source", ""
        for host, u in candidates(url):
            if host == "inline" or not pacer.wait(host):
                continue
            try:
                r = http.get(u, timeout=20, stream=True)
                if r.status_code == 429:
                    pacer.rest(host, 60)
                    status = "http 429"
                    continue
                body = r.raw.read(MAX_BYTES + 1, decode_content=True)
                if r.status_code == 200 and len(body) <= MAX_BYTES:
                    name = mint + ".img"
                    with open(os.path.join(FOLDER, name), "wb") as out:
                        out.write(body)
                    status = "ok"
                    break
                status = f"http {r.status_code}"
            except Exception:  # noqa: BLE001 - requests' and urllib3's network errors alike (a read can time out mid-body)
                status = "error"
        with lock:
            w.writerow({"mint": mint, "file": name, "status": status})
            count[0] += 1
            if count[0] % 2000 == 0:
                f.flush()
                print(f"  {count[0]:,} of {len(todo):,}", flush=True)

    with ThreadPoolExecutor(max_workers=16) as pool:
        list(pool.map(one, todo))
    f.close()


def describe(path):
    """(phash hex, animated, width, height, colorfulness, brightness) of an image file, or None."""
    from PIL import Image
    import imagehash
    try:
        im = Image.open(path)
        animated = int(getattr(im, "n_frames", 1) > 1)
        im.seek(0)
        rgb = im.convert("RGB")
        w, h = rgb.size
        small = np.asarray(rgb.resize((64, 64)), dtype=float)
        rg, yb = small[..., 0] - small[..., 1], 0.5 * (small[..., 0] + small[..., 1]) - small[..., 2]
        colorful = float(np.sqrt(rg.std() ** 2 + yb.std() ** 2) + 0.3 * np.sqrt(rg.mean() ** 2 + yb.mean() ** 2))
        return str(imagehash.phash(rgb)), animated, w, h, colorful, float(small.mean())
    except Exception:  # noqa: BLE001 - a broken or unsupported file is simply not described
        return None


# ---------------------------------------------------------------- websites
def site_of(url):
    """(kind, registrable domain) of a website link."""
    if not isinstance(url, str) or not url.strip():
        return "none", None
    host = (urlparse(url if "://" in url else "http://" + url).hostname or "").lower().removeprefix("www.")
    if not host:
        return "none", None
    if host in SOCIAL or any(host.endswith("." + s) for s in SOCIAL):
        return "social", host
    if host in PLATFORM or any(host.endswith("." + p) for p in PLATFORM):
        return "platform", host
    if host.endswith(FREE_HOSTS):
        return "free_host", host
    parts = host.split(".")
    n = 3 if ".".join(parts[-2:]) in TWO_PART else 2
    return "own", ".".join(parts[-n:])


def fetch_domains(names):
    done = set()
    if os.path.exists(RDAP):
        with open(RDAP, encoding="utf-8") as f:
            done = {json.loads(l)["domain"] for l in f if l.strip()}
    domains = set()
    for n in names:
        for url in rows(n, ["info_website"])["info_website"].dropna():
            kind, d = site_of(url)
            if kind == "own":
                domains.add(d)
    todo = sorted(domains - done)
    print(f"{len(todo):,} domains to look up ({len(done):,} done); about {len(todo) * 1.1 / 3600:.1f} h", flush=True)
    os.makedirs(os.path.dirname(RDAP), exist_ok=True)
    http = requests.Session()
    with open(RDAP, "a", encoding="utf-8") as out:
        for i, d in enumerate(todo):
            registered, status = None, "error"
            try:
                r = http.get(f"https://rdap.org/domain/{d}", timeout=20, allow_redirects=True)
                status = str(r.status_code)
                if r.status_code == 200:
                    for ev in r.json().get("events") or []:
                        if ev.get("eventAction") == "registration":
                            registered = ev.get("eventDate")
            except (requests.RequestException, ValueError):
                pass
            out.write(json.dumps({"domain": d, "registered": registered, "status": status}) + "\n")
            out.flush()
            time.sleep(1.0)
            if (i + 1) % 500 == 0:
                print(f"  {i + 1:,} of {len(todo):,}", flush=True)


# ---------------------------------------------------------------- build
def build(names, sets=("image", "website")):
    # images (described only when written: it reads every image file)
    described = {}
    if "image" in sets and os.path.exists(IMG_INDEX):
        ix = pd.read_csv(IMG_INDEX).drop_duplicates("mint", keep="last")
        for mint, file in zip(ix["mint"], ix["file"]):
            if isinstance(file, str) and file:
                d = describe(os.path.join(FOLDER, file))
                if d:
                    described[mint] = d
    # launch time of every fetched coin, to count earlier coins with the same image
    created = {}
    for n in names:
        df = rows(n, ["coin_created_at"])
        created.update(dict(zip(df["coin"], epochs(df["coin_created_at"].fillna("1970-01-01 00:00:00.000 UTC")))))
    by_hash = {}
    for mint, d in described.items():
        by_hash.setdefault(d[0], []).append(created.get(mint, 0))
    for v in by_hash.values():
        v.sort()
    # websites
    registered = {}
    if os.path.exists(RDAP):
        with open(RDAP, encoding="utf-8") as f:
            for l in f:
                r = json.loads(l)
                if r.get("registered"):
                    registered[r["domain"]] = datetime.fromisoformat(r["registered"].replace("Z", "+00:00")).timestamp()
    for n in names:
        df = rows(n, ["coin_created_at", "info_website"])
        c_epoch = epochs(df["coin_created_at"].fillna("1970-01-01 00:00:00.000 UTC"))
        img = [described.get(m) for m in df["coin"]]
        df["img_found"] = [int(d is not None) for d in img]
        for k, col in enumerate(["img_animated", "img_width", "img_height", "img_colorfulness", "img_brightness"], start=1):
            df[col] = [d[k] if d else np.nan for d in img]
        df["img_dup_before"] = [
            (sum(1 for c in by_hash[d[0]] if 0 < c < ce)) if d else np.nan for d, ce in zip(img, c_epoch)]
        sites = [site_of(u) for u in df["info_website"]]
        df["site_kind"] = [s[0] for s in sites]
        age = []
        for (kind, dom), ce in zip(sites, c_epoch):
            reg = registered.get(dom) if kind == "own" else None
            age.append((ce - reg) / 86400 if reg and ce > reg else np.nan)
        df["site_domain_age_days"] = age
        # other coins with the same site domain among this wallet's earlier moments (only earlier ones:
        # which coins enter the rows later depends on later buys, so counting them would look ahead)
        dom = [s[1] if s[0] in ("own", "free_host") else None for s in sites]
        coins, t = df["coin"].to_numpy(), df["t_epoch"].to_numpy()
        order = np.argsort(t, kind="stable")
        seen, counts = {}, np.full(len(df), np.nan)
        for _, group in groupby(order, key=lambda i: t[i]):
            group = list(group)
            for i in group:
                if dom[i] is not None:
                    s = seen.get(dom[i], set())
                    counts[i] = len(s) - (coins[i] in s)
            for i in group:  # a moment's coins count only from the next moment on
                if dom[i] is not None:
                    seen.setdefault(dom[i], set()).add(coins[i])
        df["site_domain_coins_before"] = counts
        for s in sets:
            write(n, s, df, SETS[s])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["images", "domains", "build"])
    ap.add_argument("--wallet", action="append")
    ap.add_argument("--sets", default="image,website", help=f"build: which sets to write ({', '.join(SETS)})")
    a = ap.parse_args()
    names = a.wallet or DEFAULT
    if a.step == "build":
        build(names, tuple(a.sets.split(",")))
    else:
        {"images": fetch_images, "domains": fetch_domains}[a.step](names)


if __name__ == "__main__":
    main()
