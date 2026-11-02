"""Each coin's details as they were at launch: description, image, Twitter, website and Telegram,
read from the details file the coin was launched with (its uri). Unlike Codex, which answers as of
today, this is what a trader saw: the file is written at launch (IPFS files can't change).

IPFS links are fetched through gateways that serve them (ipfs.io itself locks out quickly), each host
is paced, and a host that answers "too many requests" is rested for a while. Every coin is fetched
once and kept in data/launch_details.csv; ones that failed are tried again on the next run.
"""
import base64
import csv
import json
import os
import re
import threading
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

import requests

# ipfs.io was the third gateway until 2026-11-01: in 85,000 coins it served none and only locked us out.
GATEWAYS = [
    "https://pump.mypinata.cloud/ipfs/{}",
    "https://gateway.pinata.cloud/ipfs/{}",
]
COLUMNS = ["mint", "status", "host", "name", "symbol", "description", "image", "twitter", "website", "telegram", "fetched_at"]
MIN_GAP_S = 0.15     # between two requests to the same host
# Hosts with a gap of their own: pump's own Pinata gateway serves 80% of files and takes far more than
# the default; the public Pinata gateway starts a bot check when hit quickly.
HOST_GAP = {"pump.mypinata.cloud": 0.05, "gateway.pinata.cloud": 1.0}
REST_S = 60          # a host that says "too many requests" is left alone this long, unless it says otherwise
MAX_REST_S = 300     # and never longer than this, whatever it says
MAX_BYTES = 200_000  # details files are tiny; anything bigger isn't one


class Pacer:
    """Spaces out requests per host, and rests hosts that push back."""

    def __init__(self):
        self.lock = threading.Lock()
        self.next_ok = {}

    def wait(self, host):
        """Wait for this host's turn. False when the host is resting (it pushed back while this request
        was queued): the caller moves on to the next gateway instead of sleeping out the rest."""
        while True:
            with self.lock:
                now = time.time()
                ready = self.next_ok.get(host, 0)
                if now >= ready:
                    self.next_ok[host] = now + HOST_GAP.get(host, MIN_GAP_S)
                    return True
                if ready - now > 5:
                    return False
            time.sleep(min(1.0, ready - now))

    def rest(self, host, seconds):
        # A host may ask for an hour; five minutes is the most we sit out (the coin goes to the next
        # gateway meanwhile, and the run's later passes try again).
        with self.lock:
            self.next_ok[host] = max(self.next_ok.get(host, 0), time.time() + min(seconds, MAX_REST_S))

    def resting(self, host):
        with self.lock:
            return self.next_ok.get(host, 0) - time.time() > 5


# A real IPFS content id: "Qm" + 44 base58 characters, or a base32 id starting with "b".
CID = r"(?:Qm[1-9A-HJ-NP-Za-km-z]{44}|b[a-z2-7]{50,})"
# Hosts that turn automated requests away, so their links go through the other gateways first.
LOCKS_OUT = {"ipfs.io", "dweb.link", "w3s.link", "nftstorage.link"}


def candidates(uri):
    """(host, url) pairs to try for a uri, in order: the link itself (unless its host locks out), then,
    for real IPFS content, each gateway."""
    uri = (uri or "").strip()
    if not uri:
        return []
    if uri.startswith("data:"):
        return [("inline", uri)]
    if uri.startswith("ipfs://"):
        path = uri[len("ipfs://"):].removeprefix("ipfs/")
        return [(g.split("/")[2], g.format(path)) for g in GATEWAYS]
    host = (urllib.parse.urlparse(uri).hostname or "").lower()
    if not host:
        return []
    out = [] if host in LOCKS_OUT else [(host, uri)]
    m = re.search(rf"/ipfs/({CID}(?:/[^?#]*)?)", uri)
    if m:
        out += [(g.split("/")[2], g.format(m.group(1))) for g in GATEWAYS if g.split("/")[2] != host]
    return out


def parse_inline(uri):
    head, _, body = uri.partition(",")
    if ";base64" in head:
        body = base64.b64decode(body).decode("utf-8", "replace")
    else:
        body = urllib.parse.unquote(body)
    return json.loads(body)


def details(doc):
    """The fields we keep from a details file (formats vary a little between launch tools)."""
    if not isinstance(doc, dict):
        raise ValueError("not a JSON object")
    ext = doc.get("extensions") if isinstance(doc.get("extensions"), dict) else {}
    pick = lambda *keys: next((str(v) for k in keys for v in (doc.get(k), ext.get(k)) if v), "")
    return {
        "name": pick("name"), "symbol": pick("symbol"), "description": pick("description"),
        "image": pick("image", "image_uri"), "twitter": pick("twitter", "x"),
        "website": pick("website"), "telegram": pick("telegram"),
    }


def fetch_one(mint, uri, pacer, http):
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    last = "no usable link"
    for host, url in candidates(uri):
        try:
            if host == "inline":
                return {"mint": mint, "status": "ok", "host": host, **details(parse_inline(url)), "fetched_at": now}
            if pacer.resting(host):
                last = f"{host} resting"
                continue
            if not pacer.wait(host):
                last = f"{host} resting"
                continue
            r = http.get(url, timeout=10)
            if r.status_code == 429:
                pacer.rest(host, float(r.headers.get("Retry-After") or REST_S))
                last = f"{host} 429"
                continue
            if r.status_code != 200 or len(r.content) > MAX_BYTES:
                last = f"{host} {r.status_code}"
                continue
            return {"mint": mint, "status": "ok", "host": host, **details(r.json()), "fetched_at": now}
        except (requests.RequestException, ValueError) as e:
            last = f"{host} {type(e).__name__}"
    return {"mint": mint, "status": f"failed: {last}", "host": "", "fetched_at": now}


def read_cache(path):
    if not os.path.exists(path):
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        return {r["mint"]: r for r in csv.DictReader(f)}


def retryable(status):
    """Failures worth another try after a pause: hosts pushing back or not answering, not missing files."""
    return any(s in status for s in ("resting", "429", "Timeout", "ConnectionError", " 50"))


def fetch_missing(uris, path, workers=24, passes=3):
    """uris: {mint: uri}. Fetches every coin not yet fetched successfully; keeps the cache file current.
    Coins that failed only because hosts were pushing back get up to `passes` tries, a pause apart."""
    cache = read_cache(path)
    # A coin is fetched when it was never tried, or when it failed only because hosts pushed back or
    # did not answer. A file every host said was not there (404) is gone: launch tools delete old
    # ones, and trying again on every run found about 7% of them and cost most of the run's time.
    todo = {m: u for m, u in uris.items() if m not in cache or (cache[m].get("status") != "ok" and retryable(cache[m].get("status", "")))}
    gone = sum(1 for m in uris if m in cache and cache[m].get("status") != "ok" and not retryable(cache[m].get("status", "")))
    print(f"    launch details: {len(todo)} to fetch ({len(uris) - len(todo) - gone} already have them, {gone} gone for good)")
    pacer, http, lock = Pacer(), requests.Session(), threading.Lock()
    for attempt in range(passes):
        if not todo:
            break
        if attempt:
            print(f"    launch details: {len(todo)} were turned away by busy hosts; trying again in {REST_S} s")
            time.sleep(REST_S)
            pacer = Pacer()
        done, ok = 0, 0
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = [pool.submit(fetch_one, m, u, pacer, http) for m, u in todo.items()]
            for fut in as_completed(futures):
                row = fut.result()
                with lock:
                    cache[row["mint"]] = row
                    done += 1
                    ok += row["status"] == "ok"
                    if done % 500 == 0 or done == len(todo):
                        _write(cache, path)
                        print(f"    launch details: {done}/{len(todo)} ({ok} found)")
        todo = {m: u for m, u in todo.items() if retryable(cache[m]["status"])}
    _write(cache, path)


def _write(cache, path):
    """Save the cache, merged with what's on disk now: another collection running at the same time
    may have saved coins this one doesn't have, and a coin found by either run is kept."""
    for mint, row in read_cache(path).items():
        if mint not in cache or (row.get("status") == "ok" and cache[mint].get("status") != "ok"):
            cache[mint] = row
    part = f"{path}.{os.getpid()}.part"
    with open(part, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore", restval="")
        writer.writeheader()
        writer.writerows(cache.values())
    os.replace(part, path)
