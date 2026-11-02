"""Looks up coins' descriptions, images and social links on Codex, and keeps them in one cache file.

Codex's answers are as of the day we ask, not as of launch. The description and image come from
the coin's launch details and don't change, but links (Twitter, website) can be added later, so
they may know more than a trader did at the moment.
"""
import csv
import os
import re
import time
from datetime import datetime, timezone

import requests

API = "https://graph.codex.io/graphql"
SOLANA = 1399811149
MINT = re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$")
FIELDS = """
  address name symbol
  info { description imageLargeUrl imageSmallUrl }
  socialLinks { twitter website telegram discord }
"""
CACHE_COLUMNS = [
    "mint", "found", "name", "symbol", "description", "image_url",
    "twitter", "website", "telegram", "discord", "fetched_at",
]


def read_cache(path):
    """Every coin looked up so far, by mint."""
    if not os.path.exists(path):
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        return {row["mint"]: row for row in csv.DictReader(f)}


class Codex:
    def __init__(self, api_key, cache_path):
        if not api_key:
            raise SystemExit("CODEX_API_KEY is empty in .env.")
        self.http = requests.Session()
        self.http.headers["Authorization"] = api_key
        self.cache_path = cache_path
        self.requests_made = 0

    def fetch_missing(self, mints):
        """Look up every coin not yet in the cache. Coins Codex doesn't know are cached as missing."""
        have = read_cache(self.cache_path)
        todo = sorted({m for m in mints if MINT.match(m) and m not in have})
        print(f"    Codex: {len(todo)} coins to look up ({len(have)} already cached)")
        new_file = not os.path.exists(self.cache_path)
        with open(self.cache_path, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CACHE_COLUMNS)
            if new_file:
                writer.writeheader()
            # filterTokens takes up to 200 coins a request; whatever it doesn't return is asked
            # again through `tokens` (100 a request) before being called missing.
            for start in range(0, len(todo), 200):
                batch = todo[start:start + 200]
                found = self._filter_tokens(batch)
                rest = [m for m in batch if m not in found]
                for i in range(0, len(rest), 100):
                    found.update(self._tokens(rest[i:i + 100]))
                now = datetime.now(timezone.utc).isoformat(timespec="seconds")
                for mint in batch:
                    writer.writerow(found.get(mint) or {"mint": mint, "found": "missing", "fetched_at": now})
                f.flush()
                print(f"    Codex: {min(start + 200, len(todo))}/{len(todo)}, {self.requests_made} requests")

    def _filter_tokens(self, mints):
        ids = ", ".join(f'"{m}:{SOLANA}"' for m in mints)
        query = (
            f"{{ filterTokens(tokens: [{ids}], limit: 200, filters: {{includeScams: true}}) "
            f"{{ results {{ token {{ {FIELDS} }} }} }} }}"
        )
        data = self._post(query)
        results = ((data or {}).get("filterTokens") or {}).get("results") or []
        return self._rows([r.get("token") for r in results], "filterTokens")

    def _tokens(self, mints):
        ids = ", ".join(f'{{address: "{m}", networkId: {SOLANA}}}' for m in mints)
        data = self._post(f"{{ tokens(ids: [{ids}]) {{ {FIELDS} }} }}")
        return self._rows((data or {}).get("tokens") or [], "tokens")

    def _rows(self, tokens, how):
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        rows = {}
        for t in tokens:
            if not t or not t.get("address"):
                continue
            info = t.get("info") or {}
            links = t.get("socialLinks") or {}
            rows[t["address"]] = {
                "mint": t["address"],
                "found": how,
                "name": t.get("name") or "",
                "symbol": t.get("symbol") or "",
                "description": info.get("description") or "",
                "image_url": info.get("imageLargeUrl") or info.get("imageSmallUrl") or "",
                "twitter": links.get("twitter") or "",
                "website": links.get("website") or "",
                "telegram": links.get("telegram") or "",
                "discord": links.get("discord") or "",
                "fetched_at": now,
            }
        return rows

    def _post(self, query, tries=5):
        # The free plan allows 5 requests a second; 0.25 s apart stays under it.
        for attempt in range(tries):
            time.sleep(0.25)
            self.requests_made += 1
            r = self.http.post(API, json={"query": query}, timeout=60)
            if r.status_code in (429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(5 * (attempt + 1))
                continue
            r.raise_for_status()
            body = r.json()
            if body.get("errors"):
                raise RuntimeError(f"Codex error: {body['errors']}")
            return body.get("data")
